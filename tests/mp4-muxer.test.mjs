import test from 'node:test';
import assert from 'node:assert/strict';
import { createRequire } from 'node:module';
const require = createRequire(import.meta.url);
const { muxH264 } = require('../assets/mp4-muxer.js');

const decoderConfig = Uint8Array.from([1, 66, 224, 42, 255, 225, 0, 4, 103, 66, 224, 42, 1, 0, 2, 104, 206]);
const samples = [
  { timestamp: 0, duration: 33333, type: 'key', data: Uint8Array.from([0, 0, 0, 2, 101, 1]) },
  { timestamp: 33333, duration: 33334, type: 'delta', data: Uint8Array.from([0, 0, 0, 2, 65, 2]) },
];

function boxTypes(buffer) {
  const bytes = new Uint8Array(buffer);
  const found = [];
  function scan(start, end) {
    let offset = start;
    while (offset + 8 <= end) {
      const size = new DataView(bytes.buffer, bytes.byteOffset + offset, 4).getUint32(0);
      assert.ok(size >= 8 && offset + size <= end, `invalid box ${size} at ${offset} in ${end}`);
      const type = String.fromCharCode(...bytes.slice(offset + 4, offset + 8));
      found.push(type);
      if (['moov', 'trak', 'mdia', 'minf', 'dinf', 'stbl', 'edts'].includes(type)) scan(offset + 8, offset + size);
      if (type === 'stsd') scan(offset + 16, offset + size);
      if (type === 'avc1') scan(offset + 8 + 78, offset + size);
      offset += size;
    }
  }
  scan(0, bytes.length);
  return found;
}

test('muxes AVC samples into an MP4 with video sample tables', () => {
  const blob = muxH264({ samples, decoderConfig, width: 320, height: 240, fps: 30 });
  assert.equal(blob.type, 'video/mp4');
  assert.ok(blob.size > samples[0].data.length + samples[1].data.length);
  return blob.arrayBuffer().then(buffer => {
    const types = boxTypes(buffer);
    for (const type of ['ftyp', 'mdat', 'moov', 'trak', 'mdia', 'stbl', 'avc1', 'avcC', 'stts', 'stsc', 'stsz', 'stco', 'stss']) {
      assert.ok(types.includes(type), `missing ${type} box`);
    }
  });
});

test('rejects missing decoder configuration and invalid timestamps', () => {
  assert.throws(() => muxH264({ samples, width: 320, height: 240, fps: 30 }), /decoder configuration/i);
  assert.throws(() => muxH264({ samples: [samples[0], { ...samples[1], timestamp: 0 }], decoderConfig, width: 320, height: 240, fps: 30 }), /timestamp/i);
});
