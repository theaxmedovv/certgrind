from django.core.cache import cache


def client_ip(request):
    return request.META.get("REMOTE_ADDR", "?")


def too_many(request, name, limit, window=60):
    """IP bo'yicha `window` soniyada `limit` tadan ortiq so'rovni to'xtatadi (taxmin qilishdan himoya)."""
    key = f"rl:{name}:{client_ip(request)}"
    try:
        cache.add(key, 0, window)
        return cache.incr(key) > limit
    except Exception:
        return False
