import sublime
import sublime_plugin

class NextTabInOrderCommand(sublime_plugin.WindowCommand):
    def run(self):
        window = self.window
        active_view = window.active_view()
        views = window.views()
        
        if active_view is None or len(views) <= 1:
            return

        try:
            current_index = views.index(active_view)
            next_index = (current_index + 1) % len(views)
            window.focus_view(views[next_index])
        except ValueError:
            # Active view not in the list of views, do nothing
            pass

class PrevTabInOrderCommand(sublime_plugin.WindowCommand):
    def run(self):
        window = self.window
        active_view = window.active_view()
        views = window.views()
        
        if active_view is None or len(views) <= 1:
            return

        try:
            current_index = views.index(active_view)
            prev_index = (current_index - 1 + len(views)) % len(views)
            window.focus_view(views[prev_index])
        except ValueError:
            # Active view not in the list of views, do nothing
            pass
