export function check(ids,rows,windowOK=true,writes={index:true,site:true}) {
const errors=[];const add=(code,source)=>errors.push({code:"DWS-"+code,source});
if(!windowOK)add("D005","RUN");
for(const id of ids){const r=rows.find(x=>x.source_id===id);if(!r){add("D001",id);continue;}if(!r.url)add("D012",id);if(r.status!=="SUCCESS")add(r.authDenied?"D003":"D006",id);if(!r.evidence?.length)add("D009",id);if(!r.filters?.length)add("D007",id);
const keys=["raw","reviewed","unreviewed","duplicates","rejected","qualified","deferred"];if(keys.some(k=>!Number.isInteger(r[k])||r[k]<0))add("D006",id);else if(r.raw!==r.reviewed+r.unreviewed||r.reviewed!==r.duplicates+r.rejected+r.qualified+r.deferred)add("D013",id);if(r.unreviewed>0)add("D006",id);}
if(!writes.index)add("D010","RUN");if(!writes.site)add("D011","RUN");return {status:errors.length?"PARTIAL":"COMPLETE",errors};}
export function upsert(map,record){map.set(record.id,record);return map.size;}
