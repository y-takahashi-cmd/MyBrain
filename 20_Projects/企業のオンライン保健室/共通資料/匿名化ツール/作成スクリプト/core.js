// ---- 匿名化の本体（通信なし・保存なし） ----
const Core=(()=>{
const VAR={'髙':'高','﨑':'崎','嵜':'崎','濵':'浜','濱':'浜','德':'徳','澤':'沢','邊':'辺','邉':'辺','齋':'斎','齊':'斉','廣':'広','櫻':'桜','嶋':'島','嶌':'島','國':'国','瀨':'瀬','眞':'真','惠':'恵','榮':'栄','龍':'竜','檜':'桧','槇':'槙','𠮷':'吉'};
// 長さを変えずに字体をそろえる（位置がずれないように）
function norm(s){let o='';for(const c of s){if(c.length>1){o+=c;continue}
 const k=c.charCodeAt(0);
 if(k>=0xFF01&&k<=0xFF5E)o+=String.fromCharCode(k-0xFEE0);
 else if('－―‐‑–—−'.includes(c))o+='-';
 else o+=VAR[c]||c}return o}
const nosp=s=>norm(s).replace(/[ \u3000]/g,'');
const esc=s=>s.replace(/[.*+?^${}()|[\]\\\/-]/g,'\\$&');
const HON=/^(さん|くん|君|ちゃん|様|さま|氏|先生|社長|部長|課長|係長|主任|店長|院長|所長|会長|専務|常務|代表|マネージャー|リーダー)$/;
const STRONG=/^(さん|くん|君|ちゃん|様|さま|氏)$/;
const NOTNAME=new Set('方 達 方達 人達 皆 みな みんな お客 客 母 父 兄 姉 妹 弟 奥 旦那 嫁 子 孫 娘 息子 医者 医師 看護師 保健師 薬剤師 社員 患者 税理士 会計士 弁護士 社労士 職人 相手 担当 担当者 叔父 叔母 おじ おば じい ばあ 祖父 祖母 業者 先生 経営者 社長 部長 課長 店長 院長 所長 会長 代表 主任 リーダー マネージャー スタッフ 上司 部下 同僚 後輩 先輩 新人 お子 赤 神 何 誰 どちら こちら そちら 皆々 たく 沢山 利用者 参加者 受講生 事務所 会社 事務 パート お嬢 娘 婿 王子 王女 殿 仏 お巡り 大家 店員 お母 お父 お兄 お姉'.split(' '));
const GEN=new Set('税理士 会計 法律 総合 大学 会社 事務 社会 保険 労務士 個人 公認 会計士 弁護士 行政 書士 司法 株式 有限 合同 法人 私立 公立 市立 県立 国立 都立 町立 民間 一般 専門 大手 近所 地元 中小 他 別 同じ 大型 介護 医療 福祉 教育 建設 救急 地域 系列 動物 歯科 内科 外科 整形 皮膚 皮膚科 整形外科 心療 心療内科 精神 精神科 産婦人科 婦人科 小児科 耳鼻科 眼科 高齢 高齢者 老人 デイ サービス 調剤 担当 自分 当 本 各 全 前 元 新 現 弊 御 貴 夜間 通信 女子 男子 保健 毎日 企業 病院 事務所 クリニック 施設 学校 建築 設計 デザイン 小規模'.split(' '));
const OPRE=/^(株式会社|有限会社|合同会社|合資会社|一般社団法人|社団法人|財団法人|医療法人|社会福祉法人|学校法人|税理士法人)$/;
const OSUF=[[/^(病院|医院|クリニック|診療所|薬局|歯科)$/,'病院'],[/^(大学|高校|高等学校|中学校|中学|小学校|幼稚園|保育園|専門学校|学院|学園|短大)$/,'学校'],[/^(事務所|税理士法人)$/,'事務所'],[/^(株式会社|有限会社|合同会社|商事|商店|工業|工務店|製作所|建設|銀行|信用金庫|不動産|運輸|産業|グループ|ホールディングス|食堂|旅館|ホテル)$/,'会社'],[/^(法人|センター|施設|ホーム|荘|苑|園|会館)$/,'施設']];
const okind=s=>{for(const [r,k] of OSUF)if(r.test(s))return k};
const isKana=s=>/^[ぁ-ゖー]+$/.test(s);
const RX=[
 ['連絡先','[メールアドレス]',/[A-Za-z0-9._%+-]+@[A-Za-z0-9-]+(?:\.[A-Za-z0-9-]+)+/g],
 ['連絡先','[URL]',/(?:https?:\/\/|www\.)[A-Za-z0-9\-._~:\/?#\[\]@!$&'()*+,;=%]+/g],
 ['連絡先','[SNSのID]',/(?<![A-Za-z0-9._@])@[A-Za-z0-9_.]{3,}/g],
 ['連絡先','[電話番号]',/(?<![\d:.\-])(?:\+81[- ]?\d{1,4}|\(?0\d{1,4}\)?)[- ()]?\d{1,4}[- )]?\d{3,4}(?![\d:.\-])/g],
 ['住所','[郵便番号]',/(?:〒 ?\d{3}-?\d{4}|(?<![\d\-])\d{3}-\d{4}(?![\d\-]))/g],
 ['番号','[番号]',/(?<![\d:.,])\d{7,16}(?![\d:.,円])/g],
 ['生年月日','[生年月日]',/(?:(?:19|20)\d{2}[年\/.\-]|(?:昭和|平成|令和|大正)(?:\d{1,2}|元)年)(?: ?\d{1,2}[月\/.\-])?(?: ?\d{1,2}日?)?(?=[ 、]?(?:生まれ|生れ|生))/g],
 ['生年月日','[生年月日]',/(?<=(?:生年月日|誕生日)[はがの:： ]{0,3})(?:(?:(?:19|20)\d{2}|(?:昭和|平成|令和)\d{1,2})[年\/.\-] ?)?\d{1,2}[月\/.\-] ?\d{1,2}日?/g]];
const SENS=[
 ['安全','すぐ由香さんが確かめたい言葉',/死にたい|消えたい|いなくなりたい|自殺|自傷|リストカット|虐待|暴力を|DV/g],
 ['病気・体調',"病歴や体調",/[一-龠ァ-ヶー]{0,6}(?:癌|がん(?![ばがぎぐげごっ])|うつ病?|鬱|症候群|障害|障がい|疾患|炎(?!上)|腫瘍|梗塞|出血|喘息|糖尿病?|高血圧|貧血)|インフルエンザ|コロナ|風邪|発熱|不眠|頭痛|腰痛|腹痛|めまい|動悸|パニック|不妊|妊娠|出産|流産|生理|更年期|手術|入院|退院|通院|受診|診断|服薬|薬を|休職|復職|体調不良|体調を崩|メンタル|血糖|HbA1c|血圧|健康診断|検査|持病|既往|アレルギー|介護|認知症/g],
 ['家族','家族のこと',/お?(?:母|父|兄|姉)(?:さん|ちゃん|親)?|弟|妹|夫(?!人)|妻|旦那(?:さん)?|主人|奥さん|奥様|嫁|息子|娘|子ども|子供|お子さん|長男|次男|三男|長女|次女|三女|孫|祖父|祖母|両親|家族|離婚|結婚|再婚|別居|同居|シングル(?:マザー|ファザー)|死別|亡くな/g],
 ['年齢・日付','年齢や日付',/\d{1,3}(?:歳|才)|[一二三四五六七八九十]{1,3}歳|\d0代|(?:(?:19|20)\d{2}|(?:昭和|平成|令和)\d{1,2})年(?:\d{1,2}月)?(?:\d{1,2}日)?|\d{1,2}月\d{1,2}日|誕生日/g],
 ['仕事・経歴','仕事や経歴',/退職|転職|離職|解雇|クビ|前職|以前の会社|辞め(?:る|た|たい|よう)|昇進|降格|異動|年収|給料|月給|借金|破産|懲戒|パワハラ|セクハラ|ハラスメント|資格|受験|合格|不合格/g],
 ['国・出身','国籍や出身',/国籍|出身|外国人|中国|韓国|台湾|ベトナム|フィリピン|ネパール|ブラジル|在日|宗教|信仰/g]];
const letters=i=>i<26?String.fromCharCode(65+i):String.fromCharCode(65+Math.floor(i/26)-1)+String.fromCharCode(65+i%26);

function parseRoster(t){const out=[];for(const l of (t||'').split(/\r?\n/)){const s=l.trim();if(!s||/^[#＃※]/.test(s))continue;
 const m=s.match(/^([^:：=＝]+)[:：=＝](.+)$/);
 const names=(m?m[2]:s).split(m?/[,、，\/／・]/:/[,、，]/).map(x=>x.trim()).filter(Boolean);
 if(m)out.push({pseudo:m[1].trim(),names});else for(const n of names)out.push({pseudo:null,names:[n]})}return out}

function detect(text,tokenizer,rosterText){
 const N=norm(text);const toks=[];
 // 1行ずつ読む
 let off=0;for(const line of N.split('\n')){ if(line.trim()){let p=off;for(const t of tokenizer.tokenize(line)){const s=t.surface_form;toks.push({s,a:p,b:p+s.length,p:t.pos,d1:t.pos_detail_1,d2:t.pos_detail_2,d3:t.pos_detail_3});p+=s.length}}off+=line.length+1}
 const ents=[]; // {kind,names:Set(key),show,pseudo,on,why}
 const byKey=new Map();
 const add=(kind,raw,o={})=>{const k=nosp(raw);if(!k)return null;let e=byKey.get(k);
  if(!e){e={id:ents.length,kind,show:raw.replace(/[ \u3000]+/g,' ').trim(),keys:new Set([k]),pseudo:o.pseudo||null,on:o.on!==false,why:o.why||'',tokenOnly:!!o.tokenOnly,given:null,sur:null};ents.push(e);byKey.set(k,e)}
  else{if(o.on!==false&&!e.on){e.on=true;e.why=''} }
  return e};
 const alias=(e,raw)=>{const k=nosp(raw);if(k&&!byKey.has(k)){e.keys.add(k);byKey.set(k,e)}};
 // 名簿
 for(const r of parseRoster(rosterText)){let e=null;for(const n of r.names){
   const kind=okindOfText(r.pseudo||n);
   if(!e){e=add(kind,n,{pseudo:r.pseudo});if(!e)continue;e.roster=true}else alias(e,n);
   const sp=n.split(/[ \u3000]+/);if(kind==='人名'&&sp.length===2){alias(e,sp[0]);if(sp[1].length>1)alias(e,sp[1])}}}
 // 話している人の名前（行の頭の「名前:」）
 const sp={};for(const m of text.matchAll(/^[ \u3000]*(?:\[?[\d:.]+\]?[ \u3000]+)?([^\n:：]{1,40}?)[:：](?!\d|\/\/)/gm)){const l=m[1].replace(/\*/g,'').trim();if(/^\d/.test(l)||/[。、？！?]/.test(l))continue;sp[l]=(sp[l]||0)+1}
 for(const l in sp){const part=l.split(/[\/／|（(]/)[0].trim();const org=(l.match(/[\/／|（(]([^）)]{2,})/)||[])[1];if(sp[l]>1&&org){const o=add('会社',org.trim());if(o&&!o.why)o.why='名前の横に付いている所属・サービス名です'}if(sp[l]<2||!part||part.length>14||NOTNAME.has(part)||/^(話者|発言者|参加者|日時|日付|場所|議題|件名|氏名|名前|住所|電話|メール|質問|回答|Q|A|speaker)[ ]?[A-Z\d]*$/i.test(norm(part)))continue;
  const e=add('人名',part);const s=part.split(/[ \u3000]+/);if(e&&s.length===2){e.sur=nosp(s[0]);e.given=nosp(s[1])}}
 // 形で分かるもの
 const fixed=[];for(const [kind,lab,re] of RX)for(const m of N.matchAll(re)){fixed.push({a:m.index,b:m.index+m[0].length,kind,lab})}
 // 単語から
 const noun=t=>t&&t.p==='名詞';const isP=(t,x)=>t&&t.d1==='固有名詞'&&t.d2==='人名'&&(!x||t.d3===x);
 const single=t=>noun(t)&&/^[一-龠々]$/.test(t.s)&&t.d1!=='接尾'&&t.d1!=='数'&&t.d1!=='代名詞';
 const adj=(x,y)=>x&&y&&x.b===y.a;const used=new Set();
 const orgWalk=t=>noun(t)&&!['代名詞','非自立','数','副詞可能'].includes(t.d1)&&!(t.d1==='接尾'&&t.d2==='人名');
 for(let i=0;i<toks.length;i++){const t=toks[i];
  // 会社・施設
  if(OPRE.test(t.s)||(t.s==='株式'&&toks[i+1]?.s==='会社')){let j=i+1;if(t.s==='株式')j++;const st=j;while(j<toks.length&&j-st<6&&adj(toks[j-1],toks[j])&&orgWalk(toks[j]))j++;
   if(j>st){const raw=text.slice(t.a,toks[j-1].b),core=text.slice(toks[st].a,toks[j-1].b);if(!toks.slice(st,j).every(x=>GEN.has(x.s))){const e=add(okind(toks[j-1].s)||'会社',raw);if(core.length>1)alias(e,core);for(let k=i;k<j;k++)used.add(k);i=j-1;continue}}}
  const kd=okind(t.s);
  if(kd&&noun(t)){let j=i;while(j>0&&i-j<6&&adj(toks[j-1],toks[j])&&orgWalk(toks[j-1])&&!used.has(j-1))j--;
   const body=toks.slice(j,i);
   if(body.length&&!body.every(x=>GEN.has(x.s)||x.d1==='接尾'||x.d1==='サ変接続')){const raw=text.slice(toks[j].a,t.b);const e=add(kd,raw);
    let q=0;while(q<body.length&&body[q].d1==='固有名詞')q++;
    if(/^(株式会社|有限会社|合同会社)$/.test(t.s)&&raw.length-t.s.length>1)alias(e,raw.slice(0,-t.s.length));
    for(let k=j;k<=i;k++)used.add(k);continue}}
 }
 for(let i=0;i<toks.length;i++){const t=toks[i],n=toks[i+1],inOrg=used.has(i);
  const hon=adj(t,n)&&HON.test(n.s)&&(n.d1==='接尾'||noun(n));
  const strong=hon&&STRONG.test(n.s);
  // 姓＋名
  if(isP(t)&&t.d3!=='名'&&!inOrg){let j=i+1;if(toks[j]&&/^[ \u3000]$/.test(toks[j].s))j++;const g=toks[j];
   if(isP(g,'名')&&!(j===i+1&&!adj(t,g))){const raw=text.slice(t.a,g.b);const e=add('人名',raw);if(e&&!e.sur){e.sur=nosp(t.s);e.given=nosp(g.s)}used.add(i);used.add(j);i=j;continue}}
  if(inOrg&&!isP(t))continue;
  if(noun(t)&&t.s.length&&hon&&!NOTNAME.has(t.s)&&!['代名詞','非自立','数'].includes(t.d1)&&!(t.d1==='接尾'&&t.d2!=='一般')){
   const prop=t.d1==='固有名詞';
   if(prop||strong){let j=i;while(j>0&&adj(toks[j-1],toks[j])&&!used.has(j-1)&&!NOTNAME.has(toks[j-1].s)&&((single(toks[j-1])&&(single(toks[j])||toks[j].s.length===1))||isP(toks[j-1])))j--;
    if(!/[者師士員屋家長]$/.test(t.s)||prop){const raw=text.slice(toks[j].a,t.b);
     const plain=!prop&&(t.d1==='サ変接続'||t.d1==='副詞可能'||t.d1==='形容動詞語幹');
     add('人名',raw,{on:!plain,why:plain?'ふつうの言葉かもしれません':'',tokenOnly:raw.length<2||isKana(raw)&&raw.length<4});used.add(i);continue}}}
  if(isP(t)&&!inOrg&&!NOTNAME.has(t.s)){const weak=isKana(t.s)||t.s.length<2;add('人名',text.slice(t.a,t.b),{on:!weak,why:weak?'ふつうの言葉かもしれません':'',tokenOnly:weak});continue}
  if(inOrg)continue;
  if(t.d1==='固有名詞'&&t.d2==='組織'){if(fixed.some(f=>t.a<f.b&&f.a<t.b))continue;const lat=/^[A-Za-z0-9 .]+$/.test(t.s);if(lat&&t.s.length<2)continue;add('会社',text.slice(t.a,t.b),{on:!lat,why:lat?'ふつうの言葉かもしれません':''});continue}
  // 住所・地名
  if(t.d1==='固有名詞'&&t.d2==='地域'&&t.d3!=='国'&&t.s!=='日本'){let j=i+1,num=false;
   while(j<toks.length&&j-i<18&&adj(toks[j-1],toks[j])){const x=toks[j];
    if(x.d2==='地域'||/^(都|道|府|県|市|区|町|村|郡|丁目|番地|番|号|条|号室|階|丁|目|地)$/.test(x.s)){j++;continue}
    if(/^\d+$/.test(x.s)||/^[-ー]$/.test(x.s)&&num){num=true;j++;continue}
    if(!num&&noun(x)&&toks.slice(j+1,j+4).some((y,q)=>/^\d+$/.test(y.s)||/^[市区町村]$/.test(y.s))&&!/^(時|分|円|人)$/.test(x.s)){j++;continue}
    break}
   const raw=text.slice(t.a,toks[j-1].b);add(num?'住所':'地名',raw);i=j-1;continue}
 }
 // 名字だけ・名前だけを、同じ人のフルネームにまとめる
 const people=ents.filter(e=>e.kind==='人名'),fulls=people.filter(e=>e.sur);
 for(const e of people){if(e.sur||e.roster||e.gone)continue;const k=[...e.keys][0];
  const own=fulls.filter(f=>!f.gone&&(f.sur===k||f.given===k));
  if(own.length===1)merge(ents,byKey,e,own[0]);
  else if(own.length>1)e.why='同じ名字の人が'+own.length+'人います。だれのことか確かめてください'}
 for(const e of fulls){if(e.gone)continue;if(e.roster){if(e.given&&e.given.length>1&&!isKana(e.given)&&!byKey.has(e.given))alias(e,e.given);continue}const r=byKey.get(e.sur);if(r&&r!==e&&r.roster&&!r.keys.has([...e.keys][0])){if(![...r.keys].some(k=>k.length>e.sur.length&&k.startsWith(e.sur)))merge(ents,byKey,e,r)}
  else for(const part of [e.sur,e.given])if(part&&part.length>1&&!byKey.has(part)&&!isKana(part)&&fulls.filter(f=>!f.gone&&(f.sur===part||f.given===part)).length===1){e.keys.add(part);byKey.set(part,e)}}
 // 似た名字（聞き取りまちがいの候補）
 const live=ents.filter(e=>!e.gone);
 for(const e of live){if(e.kind!=='人名'||e.roster||e.why||e.sur)continue;const k=e.sur||[...e.keys][0];if(k.length<2)continue;
  const s=live.find(f=>f!==e&&f.kind==='人名'&&[...f.keys].some(q=>q.length===k.length&&q!==k&&[...q].filter((c,i)=>c===k[i]).length>=k.length-1&&k.length<=3&&q[0]===k[0]&&(f.roster||f.id<e.id)));
  if(s)e.why='「'+s.show+'」の聞き取りまちがいかもしれません。同じ人なら右でまとめてください'}
 const st={text,N,toks,ents:live,fixed,offFixed:false};label(st);return st}
function okindOfText(s){if(/病院|医院|クリニック|薬局/.test(s))return '病院';if(/大学|高校|学校|学院/.test(s))return '学校';if(/事務所/.test(s))return '事務所';if(/会社|サービス|法人|銀行|相談室|保健室/.test(s))return '会社';if(/施設|ホーム/.test(s))return '施設';if(/地名|住所/.test(s))return '地名';return '人名'}
function merge(ents,byKey,from,to){for(const k of from.keys){to.keys.add(k);byKey&&byKey.set(k,to)}to.on=to.on||from.on;if(!from.tokenOnly)to.tokenOnly=to.tokenOnly&&false;from.gone=true}
const BASE={'人名':'人物','会社':'会社','事務所':'事務所','病院':'病院','学校':'学校','施設':'施設','地名':'地名','住所':'住所'};
function label(st){const usedL=new Set(st.ents.map(e=>e.pseudo).filter(Boolean));const c={};
 for(const e of st.ents){if(e.pseudo||e.gone)continue;const b=BASE[e.kind]||e.kind;let l;do{c[b]=c[b]||0;l=b+letters(c[b]++)}while(usedL.has(l));e.pseudo=l;usedL.add(l)}}
function addManual(st,raw,kind){const k=nosp(raw);let e=st.ents.find(x=>x.keys.has(k));if(e){e.on=true;e.tokenOnly=false;return e}
 e={id:Math.max(-1,...st.ents.map(x=>x.id))+1,kind,show:raw.trim(),keys:new Set([k]),pseudo:null,on:true,why:'',tokenOnly:false,manual:true};st.ents.push(e);label(st);return e}
const kre=k=>[...k].map(esc).join('[ \\u3000]?');
// 置きかえる場所を決める（長い言葉を先に）
function spans(st,opt={}){const {N,toks,ents,fixed}=st;const c=[];
 for(const f of fixed)c.push({...f,out:f.lab,pr:0});
 const starts=new Map(toks.map((t,i)=>[t.a,i]));
 for(const e of ents){if(!e.on||e.gone)continue;for(const k of e.keys){
  const tokOnly=!e.manual&&(k.length<2||(isKana(k)&&k.length<4)||(e.tokenOnly&&!e.roster));
  for(const m of N.matchAll(new RegExp(kre(k),'g'))){const a=m.index,b=a+m[0].length;
   if(tokOnly){const i=starts.get(a);if(i===undefined)continue;let j=i;while(j<toks.length&&toks[j].b<b)j++;if(!toks[j]||toks[j].b!==b)continue;
     const nx=toks[j+1];const honN=nx&&nx.a===b&&HON.test(nx.s);if(!honN&&!(toks[i].d1==='固有名詞')&&!(e.roster&&k.length<2&&toks[i].p==='名詞'&&(!nx||nx.a!==b||nx.p!=='名詞')&&!(toks[i-1]&&toks[i-1].b===a&&toks[i-1].p==='名詞')))continue}
   c.push({a,b,kind:e.kind,out:e.pseudo,ent:e,pr:1})}}}
 if(opt.age)for(const m of N.matchAll(/(?<!\d)(\d{2})(?:歳|才)/g))c.push({a:m.index,b:m.index+m[0].length,kind:'年齢',out:m[1][0]+'0代',pr:2});
 c.sort((x,y)=>x.pr-y.pr||(y.b-y.a)-(x.b-x.a)||x.a-y.a);
 const taken=new Uint8Array(N.length),r=[];for(const s of c){let ok=true;for(let i=s.a;i<s.b;i++)if(taken[i]){ok=false;break}if(!ok)continue;taken.fill(1,s.a,s.b);r.push(s)}
 return r.sort((x,y)=>x.a-y.a)}
function sens(s){const n=norm(s),c=[];for(const [k,,re] of SENS)for(const m of n.matchAll(re))if(m[0])c.push({a:m.index,b:m.index+m[0].length,kind:k});
 c.sort((x,y)=>x.a-y.a||y.b-x.b);const r=[];let e=0;for(const x of c)if(x.a>=e){r.push(x);e=x.b}return r}
function build(st,opt){const sp=spans(st,opt);let out='',p=0;const pos=[];for(const s of sp){out+=st.text.slice(p,s.a);const a=out.length;out+=s.out;pos.push({a,b:out.length,kind:s.kind,ent:s.ent});p=s.b}out+=st.text.slice(p);return {out,left:sp,right:pos}}
// 仕上がりに元の名前が残っていないか
function leaks(st,out){const n=norm(out),r=[];for(const e of st.ents){if(e.gone||!e.on)continue;for(const k of e.keys){if(k.length<2||(isKana(k)&&k.length<4&&!e.manual)||nosp(e.pseudo).includes(k))continue;if(new RegExp(kre(k)).test(n))r.push(k)}}
 for(const [,lab,re] of RX){for(const m of n.matchAll(re))r.push(m[0])}return [...new Set(r)]}
return {norm,nosp,detect,spans,sens,build,leaks,addManual,merge:(st,f,t)=>{merge(st.ents,null,f,t);st.ents=st.ents.filter(e=>!e.gone)},SENS,parseRoster}})();
if(typeof module!=='undefined')module.exports=Core;
