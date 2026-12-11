#!/usr/bin/env python3
"""Reel Script Planner - plan a short-form video script with hook, body and CTA (offline, stdlib only).

Usage:
    python3 reel_script_planner.py --topic "3 AI tools for students" --seconds 30
"""
import argparse
import random

HOOKS = [
    "Stop scrolling — {topic} in {seconds} seconds.",
    "Nobody is talking about {topic}, but they should be.",
    "I tried {topic} so you do not have to. Here is what happened.",
    "3 seconds. That is all you need to understand {topic}.",
    "If you do {topic} wrong, this video will save you.",
]

BODIES = [
    "First, the problem: most people overcomplicate {topic}. Here is the simple version.",
    "Step 1: start with the basics. Step 2: practice daily. Step 3: share your progress.",
    "Here is the mistake everyone makes with {topic} — and the easy fix.",
    "Let me break {topic} into 3 simple parts you can remember.",
]

CTAS = [
    "Follow for part 2 — it gets even better.",
    "Save this reel, you will need it later.",
    "Comment '{word}' and I will send you the full guide.",
    "Share this with someone who needs {topic}.",
    "Follow for daily {topic} tips.",
]


def build_script(topic, seconds=30, seed=None):
    rng = random.Random(seed)
    word = "".join(w for w in topic.split() if w.isalnum())[:8].lower() or "guide"
    hook = rng.choice(HOOKS).format(topic=topic, seconds=seconds)
    body = rng.choice(BODIES).format(topic=topic)
    cta = rng.choice(CTAS).format(topic=topic, word=word)
    hook_s = max(3, seconds // 6)
    body_s = seconds - hook_s - 5
    plan = [
        ("0:00 - 0:%02d" % hook_s, "HOOK", hook),
        ("0:%02d - 0:%02d" % (hook_s, hook_s + body_s), "BODY", body),
        ("0:%02d - 0:%02d" % (hook_s + body_s, seconds), "CTA", cta),
    ]
    return plan


def main(argv=None):
    p = argparse.ArgumentParser(description="Plan a reel / short video script.")
    p.add_argument("--topic", required=True, help="Reel topic")
    p.add_argument("--seconds", type=int, default=30, help="Target length in seconds")
    p.add_argument("--seed", type=int, default=None)
    args = p.parse_args(argv)
    if args.seconds < 15 or args.seconds > 90:
        print("Tip: reels work best between 15 and 90 seconds (using %d anyway)." % args.seconds)
    plan = build_script(args.topic, args.seconds, args.seed)
    print("Reel script: '%s' (%d seconds)" % (args.topic, args.seconds))
    for timing, part, text in plan:
        print("\n[%s] %s" % (timing, part))
        print("  %s" % text)
    print("\nShooting checklist: good light, clear audio, captions on, hook in first 3 seconds.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
