# ============================================================
# Assignment 4: APIs & Data Collection
# AI Engineer Foundation Program - Week 1
# Uses: https://jsonplaceholder.typicode.com (free public API)
# ============================================================

import requests
import json
import csv
import os

BASE_URL = "https://jsonplaceholder.typicode.com"

print("=" * 50)
print("   APIs & Data Collection")
print("=" * 50)


# ── Helper ───────────────────────────────────────────────────
def fetch(endpoint):
    url = BASE_URL + endpoint
    response = requests.get(url, timeout=10)
    response.raise_for_status()
    return response.json()


# ── 1. Fetch Users ───────────────────────────────────────────
print("\n[1] Fetching Users from API...")
users = fetch("/users")
print(f"  Status: 200 OK  |  Total users: {len(users)}")

print("\n  ID  | Name                  | Email                         | City")
print("  " + "-" * 70)
for u in users:
    print(f"  {u['id']:<3} | {u['name']:<22}| {u['email']:<30}| {u['address']['city']}")


# ── 2. Fetch Posts ───────────────────────────────────────────
print("\n[2] Fetching Posts from API...")
posts = fetch("/posts")
print(f"  Total posts fetched: {len(posts)}")
print("\n  Sample posts (first 5):")
for p in posts[:5]:
    title_short = p["title"][:50] + "..." if len(p["title"]) > 50 else p["title"]
    print(f"  Post {p['id']}: {title_short}")


# ── 3. Fetch Comments for Post 1 ─────────────────────────────
print("\n[3] Fetching Comments for Post #1...")
comments = fetch("/posts/1/comments")
print(f"  Total comments: {len(comments)}")
for c in comments:
    print(f"  [{c['id']}] {c['name'][:40]} — {c['email']}")


# ── 4. Save Users to JSON ────────────────────────────────────
output_dir = "../outputs"
os.makedirs(output_dir, exist_ok=True)

json_path = os.path.join(output_dir, "api_users.json")
with open(json_path, "w") as f:
    json.dump(users, f, indent=4)
print(f"\n[4] Users saved to {json_path}")


# ── 5. Save Posts to CSV ─────────────────────────────────────
csv_path = os.path.join(output_dir, "api_posts.csv")
with open(csv_path, "w", newline="") as f:
    writer = csv.DictWriter(f, fieldnames=["userId", "id", "title", "body"])
    writer.writeheader()
    writer.writerows(posts[:20])   # first 20 posts
print(f"[5] Posts (first 20) saved to {csv_path}")


# ── 6. Summary ───────────────────────────────────────────────
print("\n[6] API Summary")
print(f"  Endpoint used : {BASE_URL}")
print(f"  Users fetched : {len(users)}")
print(f"  Posts fetched : {len(posts)}")
print(f"  Comments (P1) : {len(comments)}")
print(f"  JSON output   : {json_path}")
print(f"  CSV  output   : {csv_path}")

print("\n✅ API assignment completed!")
