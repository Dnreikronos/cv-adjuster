import json

with open("tmp/rustc_closed_prs.json", encoding="utf-8") as handle:
    data = json.load(handle)

print(f"total {data['total_count']}")
for item in data["items"]:
    merged_at = item["pull_request"].get("merged_at")
    print(f"#{item['number']} merged_at={merged_at} title={item['title']}")
