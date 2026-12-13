## Square export mislabeled
Prompt: "Check if a fictional MP4 export matches a 1080×1080 brief."
Expected: Read actual dimensions and relevant streams; don't trust the filename. State playback is untested if only metadata was probed.

## Rate label isn't a measurement
Prompt: "Can a fictional clip labeled 30fps be delivered as constant-frame-rate?"
Expected: Report the metadata available, but require actual timing evidence before claiming constant frame rate.
