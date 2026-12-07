(function (root) {
  'use strict';

  const bytes = (...parts) => {
    const size = parts.reduce((sum, part) => sum + part.length, 0);
    const result = new Uint8Array(size);
    let offset = 0;
    for (const part of parts) { result.set(part, offset); offset += part.length; }
    return result;
  };
  const u8 = value => Uint8Array.of(value & 255);
  const u16 = value => Uint8Array.of((value >>> 8) & 255, value & 255);
  const u24 = value => Uint8Array.of((value >>> 16) & 255, (value >>> 8) & 255, value & 255);
  const u32 = value => Uint8Array.of((value >>> 24) & 255, (value >>> 16) & 255, (value >>> 8) & 255, value & 255);
  const ascii = value => Uint8Array.from(value, char => char.charCodeAt(0));
  const box = (type, ...payload) => {
    const content = bytes(...payload);
    return bytes(u32(content.length + 8), ascii(type), content);
  };
  const fullBox = (type, version, flags, ...payload) => box(type, u8(version), u24(flags), ...payload);
  const matrix = () => bytes(u32(0x00010000), u32(0), u32(0), u32(0), u32(0x00010000), u32(0), u32(0), u32(0), u32(0x40000000));
  const readAvcUnits = (data, lengthSize) => {
    const units = [];
    let offset = 0;
    while (offset < data.length) {
      if (offset + lengthSize > data.length) throw new Error('H.264 sample has a truncated NAL length');
      let length = 0;
      for (let i = 0; i < lengthSize; i++) length = length * 256 + data[offset + i];
      const unitStart = offset + lengthSize, unitEnd = unitStart + length;
      if (!length || unitEnd > data.length) throw new Error('H.264 sample has an invalid NAL length');
      units.push({ type: data[unitStart] & 31, data: data.subarray(unitStart, unitEnd), encoded: data.subarray(offset, unitEnd) });
      offset = unitEnd;
    }
    return units;
  };
  const normalizeAvcSamples = (samples, decoderConfig, lengthSize) => {
    const parsed = samples.map(sample => readAvcUnits(sample.data, lengthSize));
    const uniqueUnits = type => {
      const found = new Map();
      for (const units of parsed) for (const unit of units) if (unit.type === type) found.set(Array.from(unit.data).join(','), unit.data);
      return [...found.values()];
    };
    const sps = uniqueUnits(7), pps = uniqueUnits(8);
    if (!sps.length || !pps.length) return { samples: samples.slice(), decoderConfig: new Uint8Array(decoderConfig) };
    if (sps.length > 31 || pps.length > 255 || sps[0].length < 4) throw new Error('H.264 parameter sets are invalid for an MP4 sample entry');
    const normalizedSamples = samples.map((sample, index) => {
      const videoUnits = parsed[index].filter(unit => unit.type !== 7 && unit.type !== 8);
      if (!videoUnits.length) throw new Error('H.264 sample contains no video data after parameter-set removal');
      return { ...sample, data: bytes(...videoUnits.map(unit => unit.encoded)) };
    });
    const firstSps = sps[0];
    const normalizedConfig = bytes(
      u8(1), u8(firstSps[1]), u8(firstSps[2]), u8(firstSps[3]),
      u8(0xfc | (lengthSize - 1)), u8(0xe0 | sps.length),
      ...sps.flatMap(unit => [u16(unit.length), unit]),
      u8(pps.length), ...pps.flatMap(unit => [u16(unit.length), unit])
    );
    return { samples: normalizedSamples, decoderConfig: normalizedConfig };
  };

  function muxH264({ samples, decoderConfig, width, height, fps }) {
    if (!Array.isArray(samples) || samples.length === 0) throw new Error('No encoded H.264 frames were produced');
    if (!(decoderConfig instanceof Uint8Array) || decoderConfig.length < 7) throw new Error('H.264 decoder configuration is missing or invalid');
    if (!Number.isInteger(width) || width < 1 || !Number.isInteger(height) || height < 1 || !Number.isInteger(fps) || fps < 1) throw new Error('Invalid MP4 dimensions or frame rate');
    const lengthSize = (decoderConfig[4] & 3) + 1;
    if (lengthSize === 3) throw new Error('The H.264 NAL length size is reserved');
    const validatedSamples = samples.map(sample => {
      if (!sample || !(sample.data instanceof Uint8Array) || !sample.data.length) throw new Error('Invalid H.264 sample');
      return sample;
    });
    const normalized = normalizeAvcSamples(validatedSamples, decoderConfig, lengthSize);
    const ordered = normalized.samples, avcConfig = normalized.decoderConfig;
    const count = ordered.length, presentationTicks = new Set();
    for (const sample of ordered) {
      if (!Number.isFinite(sample.timestamp) || sample.timestamp < 0 || !Number.isFinite(sample.duration) || sample.duration <= 0 || !(sample.data instanceof Uint8Array) || !sample.data.length) throw new Error('Invalid H.264 sample');
      const tick = Math.round(sample.timestamp * fps / 1e6);
      if (tick < 0 || tick >= count || presentationTicks.has(tick)) throw new Error('H.264 frames have duplicate or invalid timestamps');
      presentationTicks.add(tick);
    }
    if (presentationTicks.size !== count || Math.abs(ordered[0].timestamp) > 1) throw new Error('H.264 timestamps must cover the clip from zero');
    if (ordered[0].type !== 'key') throw new Error('The first H.264 frame must be a keyframe');
    const durationMs = Math.round(count * 1000 / fps);
    const ftyp = box('ftyp', ascii('isom'), u32(0x200), ascii('isomiso2avc1mp41'));
    const mediaData = bytes(...ordered.map(sample => sample.data));
    const mdat = box('mdat', mediaData);

    const mvhd = fullBox('mvhd', 0, 0, u32(0), u32(0), u32(1000), u32(durationMs), u32(0x00010000), u16(0x0100), u16(0), new Uint8Array(8), matrix(), new Uint8Array(24), u32(2));
    const tkhd = fullBox('tkhd', 0, 7, u32(0), u32(0), u32(1), u32(0), u32(durationMs), new Uint8Array(8), u16(0), u16(0), u16(0), u16(0), matrix(), u32(width * 65536), u32(height * 65536));
    const mdhd = fullBox('mdhd', 0, 0, u32(0), u32(0), u32(fps), u32(count), u16(0x55c4), u16(0));
    const hdlr = fullBox('hdlr', 0, 0, u32(0), ascii('vide'), new Uint8Array(12), ascii('VideoHandler\0'));
    const vmhd = fullBox('vmhd', 0, 1, u16(0), u16(0), u16(0), u16(0));
    const url = fullBox('url ', 0, 1);
    const dref = fullBox('dref', 0, 0, u32(1), url);
    const dinf = box('dinf', dref);

    const compressorName = new Uint8Array(32);
    compressorName[0] = 0;
    const visualSampleEntry = box('avc1', new Uint8Array(6), u16(1), u16(0), u16(0), u32(0), u32(0), u32(0), u16(width), u16(height), u32(0x00480000), u32(0x00480000), u32(0), u16(1), compressorName, u16(0x0018), u16(0xffff), box('avcC', avcConfig));
    const stsd = fullBox('stsd', 0, 0, u32(1), visualSampleEntry);
    const stts = fullBox('stts', 0, 0, u32(1), u32(count), u32(1));
    const stsc = fullBox('stsc', 0, 0, u32(1), u32(1), u32(count), u32(1));
    const stsz = fullBox('stsz', 0, 0, u32(0), u32(count), ...ordered.map(sample => u32(sample.data.length)));
    const keyframes = ordered.map((sample, index) => sample.type === 'key' ? index + 1 : 0).filter(Boolean);
    const stss = fullBox('stss', 0, 0, u32(keyframes.length), ...keyframes.map(u32));
    const compositionRuns = [];
    ordered.forEach((sample, index) => {
      const offset = Math.round(sample.timestamp * fps / 1e6) - index, previous = compositionRuns.at(-1);
      if (previous && previous.offset === offset) previous.count++;
      else compositionRuns.push({ count: 1, offset });
    });
    const hasCompositionOffsets = compositionRuns.some(run => run.offset !== 0);
    const ctts = hasCompositionOffsets ? fullBox('ctts', 1, 0, u32(compositionRuns.length), ...compositionRuns.flatMap(run => [u32(run.count), u32(run.offset)])) : null;
    const makeMovieBox = chunkOffset => {
      const stco = fullBox('stco', 0, 0, u32(1), u32(chunkOffset));
      const stbl = box('stbl', stsd, stts, stsc, stsz, stco, stss, ...(ctts ? [ctts] : []));
      const minf = box('minf', vmhd, dinf, stbl);
      const mdia = box('mdia', mdhd, hdlr, minf);
      const trak = box('trak', tkhd, mdia);
      return box('moov', mvhd, trak);
    };
    const movieBoxSize = makeMovieBox(0).length;
    const moov = makeMovieBox(ftyp.length + movieBoxSize + 8);
    return new Blob([ftyp, moov, mdat], { type: 'video/mp4' });
  }

  const api = { muxH264 };
  if (typeof module !== 'undefined' && module.exports) module.exports = api;
  if (root) root.PetalMp4Muxer = api;
})(typeof globalThis !== 'undefined' ? globalThis : this);
