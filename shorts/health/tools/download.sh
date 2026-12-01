#!/bin/bash
# Resumable download of raw clips from Google Drive. Verifies byte size.
cd "$(dirname "$0")/../../../local_refs/health/raw" || exit 1
while read name id size; do
  [ -z "$name" ] && continue
  if [ -f "$name" ] && [ "$(stat -c%s "$name")" = "$size" ]; then echo "ok $name"; continue; fi
  for try in 1 2 3; do
    curl -sL -o "$name.part" "https://drive.usercontent.google.com/download?id=$id&export=download&confirm=t"
    got=$(stat -c%s "$name.part" 2>/dev/null)
    if [ "$got" = "$size" ]; then mv "$name.part" "$name"; echo "done $name"; break; fi
    echo "bad size $name $got (try $try)"
  done
done <<LIST
IMG_8391.MOV 1_MzFjfzQRVcFgmAP09r_Q96rMKFQQ4iE 178822609
IMG_8380.MOV 1R20so6CBjsct_jyfmloJ4f-hkuQCH7xD 130306631
IMG_8381.MOV 12U3GCZ2kmzKxxSFNYfwx-S6IiQCsrmAQ 112818587
IMG_8379.MOV 1HyGltllKOaGTHmvC7zmRLDmv9l5CiyNC 75996655
IMG_8403.MOV 1AckVG101t0x8feFq0TvRb-mCCgKJ3nua 81393784
IMG_8377.MOV 1TE6D2DYUgvJIT_aAlUM7or-HmRLUvLcg 73815920
IMG_8374.MOV 1zhIQR2JJ73leriMy6Duf68s0Fs6zbrl6 71602346
IMG_8395.MOV 16JLnvQ8DEASp6-28KC09OxKc2Bcgr-1m 62809491
IMG_8375.MOV 17hQHt3sDNFEglNGAS5MwytH_TOcOTEut 61928757
IMG_8392.MOV 19Dn_HGzU4vLe9o8mxNY_1CuOIxmj_UZJ 58015100
IMG_8372.MOV 1wiTVPB-HM7IJ6cZr1mbH4rkPKclJ4Zbk 44845319
IMG_8386.MOV 1qSrSsgSqe6DsopycOftFnlVXPYKGvEly 36730956
IMG_8399.MOV 1S2NK8qz5vB-IDtRGuFe30OujKvworjEZ 34397586
IMG_8397.MOV 17mbU5TOB8-Q1IOH5B0ku9sFCLohC6mNV 32006276
IMG_8396.MOV 1SyHN9g0zapQwFuVzznRDPRjnqQIsAVWm 30843458
IMG_8401.MOV 16iTxak4Q7pJbY14HK829MzEvrhbyLnFS 28139299
IMG_8383.MOV 1GroSPh4Jf2vaIIW9LgWWFl6L22v9JJAg 22361922
IMG_8387.MOV 1WaNjGwJMJdrFcrxTsWkTxUuswQ0madek 18041497
IMG_8388.MOV 1XSlJa-Yni2lVYJc44eim4vC3kKRfaOx2 16724185
LIST
echo ALLDONE
