// real box and card pictures made by cards.py (they stay outside git)
const N={};await Promise.all('pk.png pk_front.jpg pk_side.jpg pk_pack.jpg op16.png op18.png op19.png eb05.png op13.png op13p.jpg sign.jpg meet.jpg friends.jpg logo.png st30.jpg st37.jpg st38.jpg luffy.png ace.png charizard.png mewtwo.png mew.png gengar.png pikaex.png pika1.png pika2.png pika3.png pika4.png pika5.png pika6.png back.png energy.png'.split(' ').map(async f=>{const i=new Image();i.src='/wolf/kluea/tcg/'+f;await i.decode();N[f.split('.')[0]]=i}));
export const TC=N;
