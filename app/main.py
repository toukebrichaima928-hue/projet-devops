import os
import socket
from flask import Flask, render_template, request, redirect, url_for, jsonify
import redis

app = Flask(__name__)

# Fallback in-memory storage (used locally without Redis and during unit tests)
local_tasks = []


def get_redis_client():
    redis_host = os.getenv("REDIS_HOST")
    if not redis_host:
        return None
    try:
        client = redis.Redis(
            host=redis_host,
            port=6379,
            decode_responses=True,
            socket_connect_timeout=2
        )
        client.ping()
        return client
    except redis.RedisError:
        return None


@app.route("/")
def index():
    r = get_redis_client()
    if r:
        tasks = r.lrange("tasks", 0, -1)
        storage_mode = "Redis (Cluster)"
    else:
        tasks = local_tasks
        storage_mode = "Local Memory"

    # Gets the container / Kubernetes Pod name serving this request
    pod_name = socket.gethostname()
    return render_template(
        "index.html",
        tasks=tasks,
        pod_name=pod_name,
        storage_mode=storage_mode
    )


@app.route("/add", methods=["POST"])
def add_task():
    task = request.form.get("task", "").strip()
    if task:
        r = get_redis_client()
        if r:
            r.rpush("tasks", task)
        else:
            local_tasks.append(task)
    return redirect(url_for("index"))


@app.route("/delete", methods=["POST"])
def delete_task():
    task = request.form.get("task", "")
    if task:
        r = get_redis_client()
        if r:
            r.lrem("tasks", 1, task)
        elif task in local_tasks:
            local_tasks.remove(task)
    return redirect(url_for("index"))


@app.route("/health")
def health():
    # Healthcheck endpoint used by Kubernetes
    return jsonify({"status": "ok"}), 200


if __name__ == "__main__":
    port = int(os.getenv("PORT", 5000))
    app.run(host="0.0.0.0", port=port)