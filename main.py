#!/usr/bin/env python3
"""Writes the 72-hour zero-capital $500 playbook to /output/entry.txt.

Stdlib only, no network, deterministic.
"""
import os

PLAYBOOK = """72-HOUR $500 PLAYBOOK: 5 x $100 booking pages for independent dental clinics that still book by phone. Spend: $0 (Netlify free tier).

HOUR 0-4 FIND (Google Maps): search "dentist [your city]", list 20 clinics with no online booking button. Email each from their website. Send this: "Hi, I'm [name], a local developer. I build one-page booking pages for clinics that still book by phone: $100, live in 24 hours, pay only when it's live. Can I build yours today?" No reply in 24h, send: "Following up - I can build it today for $100, live in 24h. Shall I start?"

HOUR 4-28 BUILD + GET PAID: first yes gets a one-page site (services, prices, booking form: name, phone, treatment, date, emailed to the clinic), built with your AI coding assistant on Netlify free. Send the live link + $100 PayPal invoice, paid on delivery.

HOUR 28-72 REPEAT: same script to the rest; each yes = one page in ~8 hours, $100 by PayPal on delivery. 4 more pages in 44 hours. 5 x $100 = $500 in 72h. Stop at 5."""

def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(PLAYBOOK)

if __name__ == "__main__":
    main()
