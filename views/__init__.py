"""
views/__init__.py
==================
Exports all view classes for convenient importing.
"""

from views.login_view      import LoginView
from views.sidebar_view    import SidebarView
from views.dashboard_view  import DashboardView
from views.attendance_view import AttendanceView
from views.employees_view  import EmployeesView
from views.reports_view    import ReportsView
from views.schedules_view  import SchedulesView
from views.leaves_view     import LeavesView
from views.pending_view    import PendingView

__all__ = [
    "LoginView", "SidebarView", "DashboardView", "AttendanceView",
    "EmployeesView", "ReportsView", "SchedulesView", "LeavesView", "PendingView",
]
