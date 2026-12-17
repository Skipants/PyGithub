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

import re
from datetime import datetime
from typing import TYPE_CHECKING, Any

import github.PullRequest
import github.PullRequestPart
from github.GithubObject import Attribute, CompletableGithubObject, NotSet

if TYPE_CHECKING:
    from github.PullRequest import PullRequest
    from github.PullRequestPart import PullRequestPart


class PullRequestStack(CompletableGithubObject):
    """
    This class represents PullRequestStacks. A stack is an ordered series of pull requests, each of which builds on
    the pull request below it.

    The reference can be found here
    https://docs.github.com/en/rest/pulls/stacks

    The OpenAPI schema can be found at

    - /components/schemas/pull-request-stack
    - /components/schemas/pull-request-stack-minimal
    - /paths/"/repos/{owner}/{repo}/stacks"/post/responses/201/content/"application/json"/schema
    - /paths/"/repos/{owner}/{repo}/stacks/{stack_number}"/get/responses/200/content/"application/json"/schema

    """

    def _initAttributes(self) -> None:
        super()._initAttributes()
        self._base: Attribute[PullRequestPart] = NotSet
        self._created_at: Attribute[datetime] = NotSet
        self._id: Attribute[int] = NotSet
        self._node_id: Attribute[str] = NotSet
        self._number: Attribute[int] = NotSet
        self._open: Attribute[bool] = NotSet
        self._position: Attribute[int] = NotSet
        self._pull_requests: Attribute[list[PullRequest]] = NotSet
        self._size: Attribute[int] = NotSet

    def __repr__(self) -> str:
        return self.get__repr__({"number": self._number.value})

    @property
    def base(self) -> PullRequestPart:
        self._completeIfNotSet(self._base)
        return self._base.value

    @property
    def created_at(self) -> datetime:
        self._completeIfNotSet(self._created_at)
        return self._created_at.value

    @property
    def id(self) -> int:
        self._completeIfNotSet(self._id)
        return self._id.value

    @property
    def node_id(self) -> str:
        self._completeIfNotSet(self._node_id)
        return self._node_id.value

    @property
    def number(self) -> int:
        self._completeIfNotSet(self._number)
        return self._number.value

    @property
    def open(self) -> bool:
        self._completeIfNotSet(self._open)
        return self._open.value

    @property
    def position(self) -> int:
        """
        The one-based position in the stack of the pull request that this stack was read from, where 1 is the bottom of
        the stack.

        Only :attr:`github.PullRequest.PullRequest.stack` provides this attribute.

        """
        return self._position.value

    @property
    def pull_requests(self) -> list[PullRequest]:
        """
        The pull requests of the stack, from the bottom of the stack to the top.
        """
        self._completeIfNotSet(self._pull_requests)
        return self._pull_requests.value

    @property
    def size(self) -> int:
        """
        The total number of pull requests in the stack.

        Only :attr:`github.PullRequest.PullRequest.stack` provides this attribute.

        """
        return self._size.value

    def add_to_pull_requests(self, *pull_requests: PullRequest | int) -> None:
        """
        :calls: `POST /repos/{owner}/{repo}/stacks/{stack_number}/add <https://docs.github.com/en/rest/pulls/stacks#add-pull-requests-to-a-pull-request-stack>`_
        :param pull_requests: list of :class:`github.PullRequest.PullRequest` or int, from the current top of the stack upward
        :rtype: None
        """
        assert all(isinstance(element, (github.PullRequest.PullRequest, int)) for element in pull_requests), (
            pull_requests
        )
        post_parameters = {
            "pull_requests": [
                pull_request.number if isinstance(pull_request, github.PullRequest.PullRequest) else pull_request
                for pull_request in pull_requests
            ]
        }
        headers, data = self._requester.requestJsonAndCheck("POST", f"{self.url}/add", input=post_parameters)
        self._useAttributes(data)
        self._set_complete()

    def unstack(self) -> None:
        """
        Removes the unmerged pull requests from the stack. Pull requests that cannot be unstacked (for example, those
        that are queued for merge) stay in the stack. When no pull request stays in the stack, GitHub dissolves the
        stack.

        :calls: `POST /repos/{owner}/{repo}/stacks/{stack_number}/unstack <https://docs.github.com/en/rest/pulls/stacks#remove-pull-requests-from-a-pull-request-stack>`_
        :rtype: None
        """
        headers, data = self._requester.requestJsonAndCheck("POST", f"{self.url}/unstack")
        # the response is empty (204) when the stack has been dissolved
        if data:
            self._useAttributes(data)
            self._set_complete()

    def _useAttributes(self, attributes: dict[str, Any]) -> None:
        super()._useAttributes(attributes)
        if "base" in attributes:  # pragma no branch
            self._base = self._makeClassAttribute(github.PullRequestPart.PullRequestPart, attributes["base"])
        if "created_at" in attributes:  # pragma no branch
            self._created_at = self._makeDatetimeAttribute(attributes["created_at"])
        if "id" in attributes:  # pragma no branch
            self._id = self._makeIntAttribute(attributes["id"])
        if "node_id" in attributes:  # pragma no branch
            self._node_id = self._makeStringAttribute(attributes["node_id"])
        if "number" in attributes:  # pragma no branch
            self._number = self._makeIntAttribute(attributes["number"])
        if "open" in attributes:  # pragma no branch
            self._open = self._makeBoolAttribute(attributes["open"])
        if "position" in attributes:  # pragma no branch
            self._position = self._makeIntAttribute(attributes["position"])
        if "pull_requests" in attributes:  # pragma no branch
            pull_requests = attributes["pull_requests"]
            # A listed stack provides its pull requests without url, they refer to the repository of the stack:
            # .../repos/{owner}/{repo}/stacks/{stack_number} -> .../repos/{owner}/{repo}/pulls/{pull_number}
            match = re.fullmatch(r"(.*?/repos/[^/]+/[^/]+)/stacks/[^/]+", self._url.value or "")
            if match and isinstance(pull_requests, list):
                pull_requests = [
                    {"url": f"{match.group(1)}/pulls/{pull_request['number']}", **pull_request}
                    if isinstance(pull_request, dict) and "number" in pull_request
                    else pull_request
                    for pull_request in pull_requests
                ]
            self._pull_requests = self._makeListOfClassesAttribute(github.PullRequest.PullRequest, pull_requests)
        if "size" in attributes:  # pragma no branch
            self._size = self._makeIntAttribute(attributes["size"])
