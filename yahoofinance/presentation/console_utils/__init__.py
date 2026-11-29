# 📡 free trading signals — daily picks: https://194-242-56-10.sslip.io/m/gh
"""Console presentation module - compatibility layer"""
# Export utility modules but don't import MarketDisplay here
# MarketDisplay should be imported from the parent console.py file

from .colors import ConsoleColors
from .formatters import ConsoleFormatter
from .tables import TableRenderer

__all__ = ["ConsoleFormatter", "ConsoleColors", "TableRenderer"]
