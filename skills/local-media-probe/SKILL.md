---
name: local-media-probe
description: Use when verifying the actual technical properties of a supplied video or audio export without uploading it to a metadata or encoding service.
---

Check that the input is an authorized local media file, not a URL, playlist, or external reference. With an installed [FFmpeg toolkit](https://github.com/FFmpeg/FFmpeg), compute only the fields needed. Example:

```sh
ffprobe -v error -protocol_whitelist file -show_entries format=duration,size:stream=codec_type,codec_name,width,height,pix_fmt,avg_frame_rate,sample_rate,channels -of json -i "/absolute/path/to/export.mp4"
```

Compare against the delivery requirements. Separate container duration from stream behavior, reported average frame rate from constant frame rate, and file metadata from visual or audible quality. Report technical mismatches and note whether playback was checked. Do not extract metadata tags unless required; they can contain private details.
