import re
from django.http import HttpResponseRedirect
from django.shortcuts import render
from django.urls import reverse


def _extract(pattern, text, group=1):
    match = re.search(pattern, text, flags=re.MULTILINE)
    return match.group(group).strip() if match else ""


def parse_ticket(text):
    segments = re.findall(
        r"^\s*OPEN\s+\w+\s+\d+\s+\w+\s+\d{2}[A-Z]{3}\s+([A-Z]{6})",
        text,
        flags=re.MULTILINE,
    )
    route_parts = []
    for segment in segments:
        start = segment[:3]
        end = segment[-3:]
        if not route_parts or route_parts[-1] != start:
            route_parts.append(start)
        if route_parts[-1] != end:
            route_parts.append(end)

    return {
        "tkt": _extract(r"TKT:\s*([0-9 ]+)", text),
        "name": _extract(r"NAME:\s*([A-Z0-9/ ]+?)\s{2,}", text),
        "issued": _extract(r"ISSUED:\s*([0-9A-Z]{7})", text),
        "carrier": _extract(r"PLATING CARRIER:\s*([A-Z0-9]{2})", text),
        "iata": _extract(r"IATA:\s*([0-9]+)", text),
        "equiv_bdt": _extract(r"EQUIV BDT\s*([0-9]+)", text),
        "total_bdt": _extract(r"TOTAL BDT\s*([0-9]+)", text),
        "route": " ".join(route_parts),
    }


def ticket_form(request):
    return render(request, "accounts/ticket_form.html")


def ticket_result(request):
    if request.method != "POST":
        return HttpResponseRedirect(reverse("ticket_form"))

    raw_text = request.POST.get("ticket_text", "")
    data = parse_ticket(raw_text)
    context = {
        "raw_text": raw_text,
        "data": data,
    }
    return render(request, "accounts/ticket_result.html", context)
