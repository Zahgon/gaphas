from __future__ import annotations

from math import isclose
from typing import Callable

from gi.repository import Gtk

from gaphas.geometry import Rectangle


class Scrolling:
    """Contains Gtk.Adjustment and related code."""

    def __init__(
        self, scrolling_updated: Callable[[float | None, float | None], None]
    ) -> None:
        self._scrolling_updated = scrolling_updated
        self.hadjustment: Gtk.Adjustment | None = None
        self.vadjustment: Gtk.Adjustment | None = None
        self.hscroll_policy: Gtk.ScrollablePolicy | None = None
        self.vscroll_policy: Gtk.ScrollablePolicy | None = None
        self._hadjustment_handler_id = 0
        self._vadjustment_handler_id = 0




    def update_adjustments(self, width: int, height: int, bounds: Rectangle) -> None:
        """Update scroll bar values (adjustments in GTK).

        The value will change when a scroll bar is moved.
        """
        # canvas limits (in view coordinates)
        c = Rectangle(*bounds)
        c.expand(min(width, height) / 2)
        u = c + Rectangle(width=width, height=height)

        if self.hadjustment:
            self.hadjustment.set_lower(u.x)
            self.hadjustment.set_upper(u.x1)
            self.hadjustment.set_step_increment(width // 10)
            self.hadjustment.set_page_increment(width)
            self.hadjustment.set_page_size(width)

        if self.vadjustment:
            self.vadjustment.set_lower(u.y)
            self.vadjustment.set_upper(u.y1)
            self.vadjustment.set_step_increment(height // 10)
            self.vadjustment.set_page_increment(height)
            self.vadjustment.set_page_size(height)


