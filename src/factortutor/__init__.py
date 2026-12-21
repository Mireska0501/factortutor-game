"""FactorTutor — alien-invasion polynomial factorization game.

Frontend: Phaser 3 map + vanilla JS menus (English base, EN/MY/TH switcher).
Backend: FastAPI + SymPy (diagnosis engine from the KMUTT M.Eng. thesis).
"""

from factortutor.app import app

__all__ = ["app"]
