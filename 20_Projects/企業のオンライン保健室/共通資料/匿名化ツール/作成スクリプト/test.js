const C=require('./core.js'),k=require('../kuro/package/src/kuromoji.js');
// すべて架空の文
const T=`10:00:01 --> 10:00:04
高梨 ゆず/ひなた相談室: こんにちは、北川先生。

10:00:05 --> 10:00:09
北川　誠一: よろしくお願いします。塩見さんは元気です。

10:00:10 --> 10:00:20
高梨 ゆず/ひなた相談室: 塩沼さんのお母さんが入院して、塩見も風邪で休んでいます。大野さんと大野くん、森さんと林さん、王さんが来ました。森を歩いた。王道です。

10:00:21 --> 10:00:30
北川　誠一: 皆さん忙しいので。税理士事務所はどこも同じ。ひだまり税理士法人から来た渡邉美咲さんは43歳、渡辺さんは長野県松本市中央1-2-3に住んでます。電話は090-0000-1234、mail は test@example.com です。

株式会社みどり商事の件。みどり商事はさくら病院の隣。他の病院に行った。昭和58年3月4日生まれ。髙橋健一さんと高橋由美さん、高橋さん。１２月２５日。お客さんが100万円。青空会計事務所。`;
k.builder({dicPath:__dirname+'/../kuro/package/dict'}).build((e,t)=>{
 for(const r of ['','所長：北川誠一\n社員A：塩見、塩沼\n社員B：王\n相談室：ひなた相談室']){const st=C.detect(T,t,r);console.log('=====名簿:',r);for(const x of st.ents)console.log(x.on?'○':'－',x.kind,x.pseudo,[...x.keys].join('|'),x.why);
 const b=C.build(st,{age:true});console.log(b.out);console.log('漏れ',C.leaks(st,b.out));console.log(C.sens(b.out).map(s=>b.out.slice(s.a,s.b)).join(' '))}});
