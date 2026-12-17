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

from typing import TYPE_CHECKING, Any

import github.PullRequestMergeAsyncResultDetails
from github.GithubObject import Attribute, CompletableGithubObject, NotSet

if TYPE_CHECKING:
    from github.PullRequestMergeAsyncResultDetails import PullRequestMergeAsyncResultDetails


class PullRequestMergeAsyncResult(CompletableGithubObject):
    """
    This class represents PullRequestMergeAsyncResults. Use :meth:`update` to fetch the current result of a pending
    asynchronous merge request.

    The reference can be found here
    https://docs.github.com/en/rest/pulls/pulls#get-the-result-of-an-asynchronous-merge

    The OpenAPI schema can be found at

    - /components/schemas/pull-request-merge-async-result

    """

    def _initAttributes(self) -> None:
        super()._initAttributes()
        self._details: Attribute[PullRequestMergeAsyncResultDetails] = NotSet
        self._status: Attribute[str] = NotSet

    def __repr__(self) -> str:
        return self.get__repr__({"status": self._status.value})

    @property
    def details(self) -> PullRequestMergeAsyncResultDetails:
        self._completeIfNotSet(self._details)
        return self._details.value

    @property
    def status(self) -> str:
        """
        One of "pending", "merged", "enqueued" or "failed".
        """
        self._completeIfNotSet(self._status)
        return self._status.value

    def _useAttributes(self, attributes: dict[str, Any]) -> None:
        super()._useAttributes(attributes)
        if "details" in attributes:  # pragma no branch
            self._details = self._makeClassAttribute(
                github.PullRequestMergeAsyncResultDetails.PullRequestMergeAsyncResultDetails, attributes["details"]
            )
        if "status" in attributes:  # pragma no branch
            self._status = self._makeStringAttribute(attributes["status"])
