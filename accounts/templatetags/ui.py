"""Umumiy UI yordamchilari: o'qituvchi paneli va o'quvchi kabinetining navigatsiyasi uchun.

    {% load ui %}
    <a class="t-link {% active 'room_list' 'room_create' %}">        -> joriy sahifa shulardan biri bo'lsa "is-active"
    <a class="s-link {% active 'pcep:*' %}">                         -> butun `pcep` nomlar fazosi
    <a class="t-link {% active 'pcep:manage*' css='on' %}">          -> nomi "manage" bilan boshlanganlar
"""
from django import template

register = template.Library()


def matches(match, pattern):
    """Naqsh: 'nom', 'ns:nom', 'ns:*' yoki oxirida '*' (prefiks). Nomlar fazosi aniq mos kelishi kerak."""
    if match is None:
        return False
    ns, name = pattern.split(":", 1) if ":" in pattern else ("", pattern)
    if ns != (match.namespace or ""):
        return False
    url_name = match.url_name or ""
    return url_name.startswith(name[:-1]) if name.endswith("*") else url_name == name


@register.simple_tag(takes_context=True)
def active(context, *patterns, css="is-active"):
    """Bir nechta naqsh alohida argument yoki bitta satrda bo'sh joy bilan berilishi mumkin."""
    match = getattr(context.get("request"), "resolver_match", None)
    names = [p for arg in patterns for p in str(arg).split()]
    return css if any(matches(match, p) for p in names) else ""
