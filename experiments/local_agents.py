import json, urllib.request, time
MODEL = "qwen2.5:3b"
def ask(role, task):
    payload = json.dumps({"model":MODEL,"stream":False,"messages":[{"role":"system","content":role},{"role":"user","content":task}],"options":{"num_ctx":4096,"num_predict":650,"temperature":0.4}}).encode()
    start=time.monotonic()
    with urllib.request.urlopen(urllib.request.Request("http://127.0.0.1:11434/api/chat",data=payload,headers={"Content-Type":"application/json"}),timeout=240) as response:
        result=json.load(response)
    return {"output":result["message"]["content"],"seconds":round(time.monotonic()-start,2)}
brief="QASD is a Saudi strategy execution product for CEOs. Design a premium 8-second Arabic advertising scene about the gap between strategy and execution. No invented product claims or generic rotating shapes. Specify composition, camera, typography, timing and sound."
creative=ask("You are a creative director. Produce a concrete production-ready concept in Arabic.",brief)
review=ask("You are a critical art director. Identify specific weaknesses, feasibility and unsupported claims. Reject generic work. Do not invent a quality score.",brief+"\nCandidate:\n"+creative["output"])
revision=ask("You are a production designer. Revise the concept based on the critique, preserving factual constraints.",brief+"\nConcept:\n"+creative["output"]+"\nCritique:\n"+review["output"])
with open("agent-evaluation.json","w",encoding="utf-8") as f:
    json.dump({"model":MODEL,"creative":creative,"review":review,"revision":revision,"status":"requires human visual and creative evaluation; no video produced"},f,ensure_ascii=False,indent=2)
