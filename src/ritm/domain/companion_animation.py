"""Детерминированное воспроизведение клипов без Qt и файлового ввода."""


class Animation:
    def __init__(self, manifest):
        self.manifest = manifest
        self.clip = "idle_1"
        self.index = 0
        self.mode = "idle"
        self.remaining = self.frames[0]["ms"]
        self.idle_loops = 0

    @property
    def frames(self):
        return self.manifest["clips"][self.clip]["frames"]

    def _start(self, clip):
        self.clip, self.index = clip, 0
        self.remaining = self.frames[0]["ms"]

    def _target(self):
        return "focus_loop" if self.mode == "working" else "idle_1"

    def frame(self, mode, reduced=False, elapsed=0):
        if mode != self.mode:
            old = self.clip
            self.mode = mode
            self.idle_loops = 0
            if mode == "happy":
                self._start("happy")
            elif mode == "working":
                self._start("idle_2_to_1" if old in ("idle_2", "idle_1_to_2") else "focus_start")
            elif old in ("focus_start", "focus_loop"):
                self._start("focus_end")
            else:
                self._start("idle_1")
        if reduced or mode == "paused":
            key = "idle_1" if mode in ("idle", "paused") else mode
            return self.manifest["static_frames"][key]
        self.remaining -= elapsed
        while self.remaining <= 0:
            debt = self.remaining
            if self.index + 1 < len(self.frames):
                self.index += 1
            elif self.clip == "happy" and mode == "happy":
                return self.manifest["static_frames"]["happy"]
            else:
                clip = self.manifest["clips"][self.clip]
                following = clip["end_state"]
                if self.clip == "idle_2_to_1" and mode == "working":
                    following = "focus_start"
                elif self.clip == "happy":
                    following = self._target()
                elif self.clip in ("idle_1", "idle_2"):
                    self.idle_loops += 1
                    if self.idle_loops >= 3:
                        following = "idle_1_to_2" if self.clip == "idle_1" else "idle_2_to_1"
                        self.idle_loops = 0
                self._start(following)
                self.remaining = 0
            self.remaining = self.frames[self.index]["ms"] + debt
        return self.frames[self.index]["file"]
