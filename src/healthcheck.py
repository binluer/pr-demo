"""轻量健康检查：给定目标 URL，返回是否可达与耗时。"""
import time
import urllib.request


def check(url: str, timeout: float = 5.0) -> dict:
    start = time.perf_counter()
    try:
        with urllib.request.urlopen(url, timeout=timeout) as resp:
            ok = 200 <= resp.status < 300
            status = resp.status
    except Exception as exc:  # noqa: BLE001
        ok, status = False, type(exc).__name__
    return {
        "url": url,
        "ok": ok,
        "status": status,
        "elapsed_ms": round((time.perf_counter() - start) * 1000, 1),
    }


if __name__ == "__main__":
    for target in ("https://api.github.com", "https://example.com"):
        print(check(target))
