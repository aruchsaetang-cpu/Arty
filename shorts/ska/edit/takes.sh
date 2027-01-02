# single takes without burned-in words, cut from the owner's recordings (takes.txt: name file from to slow-down) -> WOLF/ska/v_<name>.  takes.sh <clean dir> <ska dir>
export C=$1 O=$2; one(){ d=$O/v_$1; [ -d $d ] && return; mkdir -p $d; f="setpts=$5*(PTS-STARTPTS)"; [ $5 = 1 ] || f="$f,minterpolate=fps=24:mi_mode=mci:mc_mode=aobmc:vsbmc=1:scd=none"
ffmpeg -v error -ss $3 -to $4 -i $C/$2.mp4 -vf "$f" -q:v 2 $d/%04d.jpg; }; export -f one; xargs -P4 -L1 bash -c 'one "$@"' _ < $(dirname $0)/takes.txt
