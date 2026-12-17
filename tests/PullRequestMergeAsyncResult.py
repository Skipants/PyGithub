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

from . import Framework


class PullRequestMergeAsyncResult(Framework.TestCase):
    def setUp(self):
        super().setUp()
        pull = self.g.withLazy(True).get_repo("Skipants/PyGithub").get_pull(2)
        self.result = pull.get_merge_async_result("206d3dc5-4bb4-4b94-b1bb-0be08e16c1c7")

    def testAttributes(self):
        result = self.result
        self.assertEqual(result.status, "merged")
        self.assertEqual(repr(result), 'PullRequestMergeAsyncResult(status="merged")')
        self.assertEqual(repr(result.details), 'PullRequestMergeAsyncResultDetails(message="Pull request was merged.")')
        self.assertIsNone(result.details.bypass_rules)
        self.assertIsNone(result.details.expected_head_sha)
        self.assertIsNone(result.details.merge_action)
        self.assertIsNone(result.details.merge_method)
        self.assertEqual(result.details.message, "Pull request was merged.")
        self.assertEqual(result.details.sha, "9c91e2bfc2c6cc0c78172d6d9a05989074bea2a7")
        self.assertIsNone(result.details.uuid)
        self.assertEqual(
            result.url, "/repos/Skipants/PyGithub/pulls/2/merge-async/206d3dc5-4bb4-4b94-b1bb-0be08e16c1c7"
        )
