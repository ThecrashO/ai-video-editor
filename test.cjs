const assert = require('node:assert/strict');
const html = require('node:fs').readFileSync('index.html','utf8');
const script = html.split('<script>')[1].split('</script>')[0];
new Function(script);
const {parseSrt,selectIds,build,demo,styles} = new Function(script.split('const $=')[0]+';return {parseSrt,selectIds,build,demo,styles}')();
assert.equal(styles.length,8);
for(const fps of [24,25,30]){
  const c=parseSrt(demo.replace(/\n/g,'\r\n'),fps);
  const r=build(c,selectIds('{"keep":[1,3,4]}',4),fps,'A001.mp4',3600*fps);
  assert.equal(r.plan.frames,Math.floor(7.5*fps));
  assert.equal(r.edl.match(/FROM CLIP NAME/g).length,2);
  assert.ok(r.edl.includes('01:00:00:00 01:00:02:00'));
  assert.ok(r.srt.includes('00:00:02,000 --> 00:00:05,000'));
  assert.ok(r.srt.includes(fps===25?'00:00:07,480':'00:00:07,500'));
  assert.ok(!r.srt.includes('ပြန်စမယ်'));
  assert.equal(parseSrt(r.srt,fps).length,3);
}
for(const keep of [[],[0],[3,2],[2,2],[5],['2']]) assert.throws(()=>selectIds(JSON.stringify({keep}),4));
assert.throws(()=>parseSrt('bad data',25));
assert.throws(()=>parseSrt(demo.replace('03,500','02,500'),25));
assert.throws(()=>parseSrt(demo,29.97));
console.log('Cut Desk checks passed');