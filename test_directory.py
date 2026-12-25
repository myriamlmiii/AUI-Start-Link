import unittest
from unittest.mock import Mock
from directory import demo_projects, filter_projects, get_projects, get_user


class DirectoryTests(unittest.TestCase):
    def test_filters(self):
        rows = filter_projects(demo_projects(), "Tech", "Active", 12000, 12000)
        self.assertEqual(rows[0]["Name"], "Solar Lens")
        self.assertEqual(len(rows), 1)
        self.assertEqual(filter_projects(rows, "All", "Completed", 0, 20000), [])

    def test_no_session(self):
        client = Mock()
        client.auth.get_session.return_value = None
        with self.assertRaises(PermissionError):
            get_projects(client)
        client.table.assert_not_called()

    def test_expired_session(self):
        client = Mock()
        client.auth.get_user.side_effect = ValueError()
        self.assertIsNone(get_user(client))
        with self.assertRaises(PermissionError):
            get_projects(client)
        client.table.assert_not_called()

    def test_projection(self):
        client = Mock()
        get_projects(client)
        client.table.assert_called_once_with("projects")
        client.table.return_value.select.assert_called_once_with("Name,Field,Status,Funding")
