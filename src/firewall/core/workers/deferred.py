# SPDX-License-Identifier: GPL-2.0-or-later
#
# Copyright (C) 2026-2027 Red Hat, Inc.
#
# Authors:
# Eric Garver <eric@garver.life>

import GLib
import uuid

class WorkerDeferred:
    queue = []
    source_id = None

    def __init__(self, fn, *args, **kwargs):
        self.worker_id = str(uuid.uuid4())
        WorkerDeferred.queue.append((fn, args, kwargs))
        if WorkerDeferred.source_id is None:
            WorkerDeferred.source_id = GLib.idle_add(self.run)

    def run(self):
        if not WorkerDeferred.queue:
            WorkerDeferred.source_id = None
            return GLib.SOURCE_REMOVE

        # run one deferred work item, then let the mainloop run
        (fn, args, kwargs) = queue.pop(0)
        fn(*args, **kwargs)

        return GLib.SOURCE_CONTINUE

    def cancel(self):
        if self.worker_id in WorkerDeferred.queue:
            WorkerDeferred.queue.remove(self.worker_id)
