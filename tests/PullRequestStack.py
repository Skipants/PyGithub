############################ Copyrights and license ############################
#                                                                              #
#                                                                              #
# This file is part of PyGithub.                                               #
# http://pygithub.readthedocs.io/                                              #
#                                                                              #
# PyGithub is free software: you can redistribute it and/or modify it under    #
# the terms of the GNU Lesser General Public License as published by the Free  #
# Software Foundation, either version 3 of the License, or (at your option)    #
# any later version.                                                           #
#                                                                              #
# PyGithub is distributed in the hope that it will be useful, but WITHOUT ANY  #
# WARRANTY; without even the implied warranty of MERCHANTABILITY or FITNESS    #
# FOR A PARTICULAR PURPOSE. See the GNU Lesser General Public License for more #
# details.                                                                     #
#                                                                              #
# You should have received a copy of the GNU Lesser General Public License     #
# along with PyGithub. If not, see <http://www.gnu.org/licenses/>.             #
#                                                                              #
################################################################################

from __future__ import annotations

from datetime import datetime, timezone

from . import Framework


class PullRequestStack(Framework.TestCase):
    def setUp(self):
        super().setUp()
        self.repo = self.g.withLazy(True).get_repo("Skipants/PyGithub")
        self.stack = self.repo.get_stack(4)

    def testAttributes(self):
        stack = self.stack
        self.assertEqual(repr(stack), "PullRequestStack(number=4)")
        self.assertEqual(stack.base.ref, "main")
        self.assertEqual(stack.created_at, datetime(2026, 12, 17, 16, 41, 13, tzinfo=timezone.utc))
        self.assertEqual(stack.id, 5380283)
        self.assertEqual(stack.node_id, "PRS_kwDOWXaTI84AUhi7")
        self.assertEqual(stack.number, 4)
        self.assertEqual(stack.open, True)
        self.assertIsNone(stack.position)
        self.assertListKeyEqual(stack.pull_requests, lambda p: p.number, [1, 2])
        self.assertEqual(stack.pull_requests[0].title, "Stack test 1")
        self.assertEqual(stack.pull_requests[0].state, "open")
        self.assertEqual(stack.pull_requests[0].head.ref, "stack-test-1")
        self.assertEqual(stack.pull_requests[0].base.ref, "main")
        self.assertEqual(stack.pull_requests[1].head.ref, "stack-test-2")
        self.assertEqual(stack.pull_requests[1].base.ref, "stack-test-1")
        self.assertIsNone(stack.size)
        self.assertEqual(stack.url, "https://api.github.com/repos/Skipants/PyGithub/stacks/4")

    def testAddToPullRequests(self):
        self.assertIsNone(self.stack.add_to_pull_requests(self.repo.get_pull(3)))
        self.assertListKeyEqual(self.stack.pull_requests, lambda p: p.number, [1, 2, 3])

    def testUnstack(self):
        self.assertIsNone(self.stack.unstack())
        self.assertEqual(self.repo.get_stacks().totalCount, 0)

    def testUnstackWithMergedPullRequests(self):
        stack = self.repo.get_stack(5)
        self.assertIsNone(stack.unstack())
        # the merged pull requests stay in the stack
        self.assertEqual(stack.open, False)
        self.assertListKeyEqual(stack.pull_requests, lambda p: p.number, [1, 2])
        self.assertListKeyEqual(stack.pull_requests, lambda p: p.state, ["closed", "closed"])
