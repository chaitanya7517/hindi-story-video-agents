"""सब्ज़ीपुर भाग 1: "बाढ़ में बहा छोटू!" — vertical 3D Short (~50 s). Writes 2/3/4 JSON + prompts.json."""
import json
V = "projects/kuber-ganesh/voices/"; G = "projects/ganesh-dadi/voices/"
CH = {
 "Dadi":   ("", V + "dadi.wav", "त्योहार आने वाला था और उसके पापा दिन-रात मिट्टी के दीये बना रहे थे। पापा बहुत थक गए थे।", ""),
 "Chhotu": ("छोटू", V + "golu.wav", "यह छोटा दीया मेरे पापा की मदद करेगा। इसमें मेरा बहुत सारा प्यार है!",
            "Chhotu, a tiny cute round red tomato boy with a small green leaf hat, huge glossy brown eyes, tiny arms and legs"),
 "Mirchi": ("मिर्ची मौसी", G + "meena.wav", "यह छोटा दीया मेरे पापा की मदद करेगा। इसमें मेरा बहुत सारा प्यार है!",
            "Mirchi Maasi, a tall thin sly green chilli lady villain with narrow eyes, a sharp smirk and a red dupatta"),
 "Kaddu":  ("दादा कद्दू", V + "baba.wav", "अरे वाह! मिठी बेटा, तुम्हारे प्यार भरे दीये ने तो पूरे गाँव में उजाला कर दिया!",
            "Dada Kaddu, a big kind old orange pumpkin grandpa with white moustache, round glasses and a walking stick"),
}
STYLE = "3D Pixar style animated movie still, vertical frame, extremely vibrant saturated colors, glossy subsurface skin, cinematic lighting, big expressive glossy eyes, emotional face, high detail, no text, no letters"
S = [
 ("{Chhotu} clinging terrified to a floating mango leaf in a rushing flooded village stream, big splashes, tears in his eyes, screaming for help, dramatic stormy light",
  [("Chhotu", "बचाओ! कोई बचाओ! दादा जी!")]),
 ("a colorful happy vegetable village fair at morning, {Kaddu} walking with {Chhotu} sitting on his shoulder, both laughing, balloons, sweets stalls, flowers, bright sunshine",
  [("Dadi", "उसी सुबह, सब्ज़ीपुर में मेला लगा था। छोटू टमाटर अपने दादा कद्दू के साथ बहुत ख़ुश था।")]),
 ("{Mirchi} hiding behind a wooden rope bridge over a stream, secretly cutting the rope with a small knife, evil smirk, looking sideways, sunny village behind",
  [("Dadi", "पर मिर्ची मौसी को छोटू से जलन थी।"), ("Mirchi", "हा हा! आज यह छोटू मेले तक नहीं पहुँचेगा!")]),
 ("{Chhotu} falling from a breaking wooden rope bridge into a rushing stream, planks flying, shocked open mouth, splash below, dramatic action",
  [("Dadi", "जैसे ही छोटू पुल पर पहुँचा… कड़ाक! पुल टूट गया!")]),
 ("{Chhotu} on a small mango leaf boat racing towards the edge of a huge waterfall, mist and rainbow, terrified face, wide shot from behind showing the drop",
  [("Chhotu", "आगे तो झरना है! मैं गिर जाऊँगा!")]),
 ("{Kaddu} running along the river bank and stretching his long wooden walking stick towards the water, determined brave face, splashes",
  [("Kaddu", "छोटू! घबराओ मत! मेरी छड़ी पकड़ो!")]),
 ("close-up of an old wooden walking stick snapping in two over a rushing river, splinters flying, water droplets, dramatic slow motion",
  [("Dadi", "छोटू ने छड़ी पकड़ी… पर तभी… छड़ी टूट गई!")]),
 ("{Chhotu} hanging on the very edge of a giant waterfall holding a thin root with one hand, tears, looking up for help, huge drop below, epic dramatic light",
  [("Chhotu", "दादा जी…!"), ("Dadi", "क्या छोटू बच पाएगा? और मिर्ची मौसी को सज़ा मिलेगी? देखिए भाग दो में!")]),
]
chars = [{"name": k, "hindi_name": v[0], "voice": "f5", "ref": v[1], "ref_text": v[2], "look": v[3]} for k, v in CH.items()]
json.dump({"style": "3D FLUX vertical Short", "narrator_voice": "Dadi", "characters": chars}, open("3-characters.json", "w"), ensure_ascii=False, indent=1)
shots, prompts = [], []
for i, (img, lines) in enumerate(S):
    sid, pid = f"s{i + 1:02d}", f"p{i + 1:02d}"
    shots.append({"id": sid, "scene": 1 if i == 0 else 2 if i == 1 else 3, "location": "sabzipur", "set": "sabzipur", "image": pid, "clip": None, "lines": [{"speaker": s, "text": t} for s, t in lines]})
    prompts.append({"id": pid, "prompt": img, "seed": 300 + i, "w": 768, "h": 1344})
json.dump({"shots": shots}, open("4-storyboard.json", "w"), ensure_ascii=False, indent=1)
json.dump({"model": "flux", "style": STYLE, "characters": {k: v[3] for k, v in CH.items() if v[3]}, "images": prompts}, open("prompts.json", "w"), ensure_ascii=False, indent=1)
json.dump({"series": "सब्ज़ीपुर", "episode": 1, "title": "बाढ़ में बहा छोटू! 😱 | सब्ज़ीपुर भाग 1", "moral": "", "audience": "family, not made for kids"}, open("2-script.json", "w"), ensure_ascii=False, indent=1)
w = sum(len(l["text"].split()) for s in shots for l in s["lines"]); print(f"{len(shots)} shots, {sum(len(s['lines']) for s in shots)} lines, {w} words (~{w / 2.3:.0f} s)")
