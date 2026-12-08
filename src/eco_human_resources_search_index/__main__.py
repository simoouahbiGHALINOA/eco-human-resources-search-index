"""Run a synthetic workplace-event ledger example."""

import gc
import os
from tempfile import mkstemp

from . import EcoHumanResourcesSearchIndexStore


def main() -> None:
    descriptor, database = mkstemp(suffix=".sqlite")
    os.close(descriptor)
    try:
        store = EcoHumanResourcesSearchIndexStore(database)
        record = store.append({"kind": "workplace-event", "status": "active"})
        print(record)
        print(f"verified={store.verify()}")
    finally:
        gc.collect()
        if os.path.exists(database):
            os.unlink(database)


if __name__ == "__main__":
    main()
