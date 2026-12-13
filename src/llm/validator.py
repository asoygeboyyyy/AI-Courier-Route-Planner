# Catatan: kerangka berkas ini dibuat dengan bantuan AI (Claude); lihat Lampiran A dokumen M2.
"""Validator keluaran LLM: aturan V1-V5 dan fallback template (Bagian 5.4). Milestone 4."""


def validate_message(raw_output, facts):
    """Kembalikan (lolos: bool, daftar_kode_gagal: list[str])."""
    raise NotImplementedError("TODO M4")


def fallback_message(facts):
    """Template statis juga menjadi baseline pesan."""
    raise NotImplementedError("TODO M4")
