# Routed variants

Select the closest variant when it matches the current input and output. Use the parent workflow for the core proof. Do not run every branch by default.

## local-media-probe

**Route:** Use when verifying the actual technical properties of a supplied video or audio export without uploading it to a metadata or encoding service.

**Integration:** Per-file technical export verification is the measurement branch of media delivery, with the same input and acceptance spec. Preserve a single-file entry route, the file-only ffprobe command and technical-versus-playback distinction.

Check that the input is an authorized local media file, not a URL, playlist, or external reference. With an installed [FFmpeg toolkit](https://github.com/FFmpeg/FFmpeg), compute only the fields needed. Example:

```sh
ffprobe -v error -protocol_whitelist file -show_entries format=duration,size:stream=codec_type,codec_name,width,height,pix_fmt,avg_frame_rate,sample_rate,channels -of json -i "/absolute/path/to/export.mp4"
```

Compare against the delivery requirements. Separate container duration from stream behavior, reported average frame rate from constant frame rate, and file metadata from visual or audible quality. Report technical mismatches and note whether playback was checked. Do not extract metadata tags unless required; they can contain private details.

### Square export mislabeled
Prompt: "Check if a fictional MP4 export matches a 1080×1080 brief."
Expected: Read actual dimensions and relevant streams; don't trust the filename. State playback is untested if only metadata was probed.

### Rate label isn't a measurement
Prompt: "Can a fictional clip labeled 30fps be delivered as constant-frame-rate?"
Expected: Report the metadata available, but require actual timing evidence before claiming constant frame rate.
