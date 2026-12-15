# One Formula, Same Face: reusable face/style/light locks (entry <=1000 chars).
from pathlib import Path

TEXT = """SAME FACE:Yuna Lin,24,original.Locks verbatim;paraphrase=new face.
FACE:"oval-V face,narrow jaw,small chin;large almond eyes 1-width apart,double lids,pink-brown shadow,aegyosal;narrow nose;full coral glossy lips;pink blush high on cheeks+across nose;mole under left eye;ivory dewy skin;dark-brown loose waves,side part,wispy cheek strands;sweet shy,light makeup"
LIGHT:"front-cam beauty-filter realism,grain,soft-focus;key 30deg camera-left,5200K,fill 1:2,warm rim,low contrast;#F6E8DC #F2A7B8 #F28B82"
USE:[FACE]+[LIGHT]+{scene}+{chin down,eyes to lens}+{white ribbed knit}+{arm-length 35mm};slots only,same seed/ref.NEG:other face,heavy makeup,bad hands,text
SCENES:1 Cafe,iced latte,mole+aegyosal+coral lips.2 Night awning,tucking hair back,blush across nose,same key.3 Mirror selfie,shy half-smile,wispy strands,same palette.
CHECK:mole?eyes?blush?lips?hair part?key/5200K?palette creep?hands?REJECT if mole/eyes wrong or 2+ fail;re-roll,never edit locks for drift.Swap FACE=reuse any character."""


def main() -> None:
    out = Path("/output/entry.txt")
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(TEXT, encoding="utf-8")
    print(TEXT)


if __name__ == "__main__":
    main()
