PullRequest
===========

Create a new Pull Request
-------------------------

.. code-block:: python

    >>> repo = g.get_repo("PyGithub/PyGithub")
    >>> body = '''
    >>> SUMMARY
    >>> Change HTTP library used to send requests
    >>>
    >>> TESTS
    >>>   - [x] Send 'GET' request
    >>>   - [x] Send 'POST' request with/without body
    >>> '''
    >>> pr = repo.create_pull(base="master", head="develop", title="Use 'requests' instead of 'httplib'", body=body)
    >>> pr
    PullRequest(title="Use 'requests' instead of 'httplib'", number=664)

Get Pull Request by Number
---------------------------

.. code-block:: python

    >>> repo = g.get_repo("PyGithub/PyGithub")
    >>> pr = repo.get_pull(664)
    >>> pr
    PullRequest(title="Use 'requests' instead of 'httplib'", number=664)

Get Pull Requests by Query
--------------------------

.. code-block:: python

    >>> repo = g.get_repo("PyGithub/PyGithub")
    >>> pulls = repo.get_pulls(state='open', sort='created', base='master')
    >>> for pr in pulls:
    ...    print(pr.number)
    ...
    400
    861
    875
    876

Add and modify Pull Request comment
-----------------------------------

.. code-block:: python

    >>> repo = g.get_repo("PyGithub/PyGithub")
    >>> pr = repo.get_pull(2390)
    >>> last_commit = pr.get_commits()[pr.commits - 1]
    >>> comment = pr.create_comment("This is a comment", last_commit, "file.txt", 0)
    >>> comment
    PullRequestComment(user=NamedUser(login="anonymous"), id=1057297855)
    >>> comment.body
    'This is a comment'
    >>> comment.edit("This is a modified comment")
    >>> comment.body
    'This is a modified comment'

Create and inspect a stack of Pull Requests
-------------------------------------------

A stack is an ordered series of pull requests, where the base branch of each pull request is the head branch
of the pull request below it.

.. code-block:: python

    >>> repo = g.get_repo("PyGithub/PyGithub")
    >>> stack = repo.create_stack([664, 665])
    >>> stack
    PullRequestStack(number=667)
    >>> stack.add_to_pull_requests(666)
    >>> [pr.number for pr in stack.pull_requests]
    [664, 665, 666]
    >>> pr = repo.get_pull(665)
    >>> pr.stack.number
    667
    >>> pr.stack.position
    2
    >>> pr.stack.base.ref
    'master'

Merge a stack of Pull Requests
------------------------------

A stacked pull request has to be merged asynchronously. This also merges all open pull requests below it in the stack.

.. code-block:: python

    >>> pr = repo.get_pull(665)
    >>> result = pr.merge_async(merge_method="squash")
    >>> result.status
    'pending'
    >>> while result.status == "pending":
    ...    time.sleep(1)
    ...    result.update()
    ...
    >>> result.status
    'merged'
    >>> result.details.sha
    '9c91e2bfc2c6cc0c78172d6d9a05989074bea2a7'
