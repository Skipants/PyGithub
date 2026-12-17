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

from typing import Any

from github.GithubObject import Attribute, NonCompletableGithubObject, NotSet


class PullRequestMergeAsyncResultDetails(NonCompletableGithubObject):
    """
    This class represents PullRequestMergeAsyncResultDetails. Which attributes are provided depends on the status of
    the :class:`github.PullRequestMergeAsyncResult.PullRequestMergeAsyncResult`.

    The reference can be found here
    https://docs.github.com/en/rest/pulls/pulls#get-the-result-of-an-asynchronous-merge

    The OpenAPI schema can be found at

    - /components/schemas/pull-request-merge-async-result/properties/details

    """

    def _initAttributes(self) -> None:
        self._bypass_rules: Attribute[bool] = NotSet
        self._expected_head_sha: Attribute[str] = NotSet
        self._merge_action: Attribute[str] = NotSet
        self._merge_method: Attribute[str] = NotSet
        self._message: Attribute[str] = NotSet
        self._sha: Attribute[str] = NotSet
        self._uuid: Attribute[str] = NotSet

    def __repr__(self) -> str:
        return self.get__repr__({"message": self._message.value})

    @property
    def bypass_rules(self) -> bool:
        return self._bypass_rules.value

    @property
    def expected_head_sha(self) -> str:
        return self._expected_head_sha.value

    @property
    def merge_action(self) -> str:
        return self._merge_action.value

    @property
    def merge_method(self) -> str:
        return self._merge_method.value

    @property
    def message(self) -> str:
        return self._message.value

    @property
    def sha(self) -> str:
        return self._sha.value

    @property
    def uuid(self) -> str:
        return self._uuid.value

    def _useAttributes(self, attributes: dict[str, Any]) -> None:
        if "bypass_rules" in attributes:  # pragma no branch
            self._bypass_rules = self._makeBoolAttribute(attributes["bypass_rules"])
        if "expected_head_sha" in attributes:  # pragma no branch
            self._expected_head_sha = self._makeStringAttribute(attributes["expected_head_sha"])
        if "merge_action" in attributes:  # pragma no branch
            self._merge_action = self._makeStringAttribute(attributes["merge_action"])
        if "merge_method" in attributes:  # pragma no branch
            self._merge_method = self._makeStringAttribute(attributes["merge_method"])
        if "message" in attributes:  # pragma no branch
            self._message = self._makeStringAttribute(attributes["message"])
        if "sha" in attributes:  # pragma no branch
            self._sha = self._makeStringAttribute(attributes["sha"])
        if "uuid" in attributes:  # pragma no branch
            self._uuid = self._makeStringAttribute(attributes["uuid"])
