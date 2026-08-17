import os, csv
from datetime import datetime, timezone
from entity_resolver import EntityResolver

os.makedirs("data", exist_ok=True)
now=datetime.now(timezone.utc).isoformat()

datasets={
"startups.csv":(
["schemaVersion","recordType","source.name","source.url","content.entityName","content.data.employeeCount","collectedAt"],
[["1.0","STARTUP","Crunchbase","https://www.crunchbase.com/","OpenAI","",""+now],
 ["1.0","STARTUP","Crunchbase","https://www.crunchbase.com/","Anthropic","",""+now]]),
"products.csv":(
["schemaVersion","recordType","source.name","source.url","content.startupName","content.pricingModel","collectedAt"],
[["1.0","PRODUCT","OpenAI","https://openai.com/","OpenAI","PAID",now],
 ["1.0","PRODUCT","Anthropic","https://www.anthropic.com/","Anthropic","PAID",now]]),
"research_papers.csv":(
["schemaVersion","recordType","content.title","content.paper_url","content.github_url","content.github_stars","content.published_date"],
[["1.0","RESEARCH_PAPER","Attention Is All You Need","https://arxiv.org/abs/1706.03762","https://github.com/tensorflow/tensor2tensor","","2017-06-12T00:00:00+00:00"]]),
"jobs.csv":(
["schemaVersion","recordType","content.company","content.date","content.is_remote","content.role_family"],
[["1.0","JOB","Example company",now,"TRUE","Engineering"]]),
"news.csv":(
["schemaVersion","recordType","source.name","source.url","content.date"],
[["1.0","NEWS","Example source","https://example.com/",now]]),
"entity_mapping_log.csv":(
["rawName","canonicalName","reason"],
[["Open AI","OpenAI","seed alias"],["OpenAI, Inc.","OpenAI","normalized legal suffix"],["DeepMind","Google DeepMind","seed alias"]])
}
for fn,(head,rows) in datasets.items():
    with open("data/"+fn,"w",newline="",encoding="utf-8") as f:
        w=csv.writer(f); w.writerow(head); w.writerows(rows)

r=EntityResolver()
print("Pipeline demo completed.")
for x in ["Open AI","OpenAI, Inc.","DeepMind"]:
    print(x,"->",r.resolve(x))
