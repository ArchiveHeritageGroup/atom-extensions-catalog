# Request to Publish - User Guide

Request to Publish handles one question that every image archive gets: "may I use this
image in my book, article or exhibition?" A requester fills in a form on the record, staff
review it, and the request ends approved or rejected, with the institution's notes kept
beside it. The plugin is `ahgRequestToPublishPlugin`.

This guide covers what each side does. Table names, routes and the code behind them are in
the [technical reference](technical/ahgRequestToPublishPlugin.md), and a one-page overview of
the flow is in `request-to-publish-flow-guide.docx`.

## For the requester

On a record that has the plugin enabled, a **Request to Publish** button sits on the record
page (archival descriptions and museum objects). It opens a form at
`/requestToPublish/submit/<record>`.

| Field | Required |
|---|---|
| Name and surname | Yes |
| Email | Yes |
| Planned use: where and how the image will be published | Yes |
| Phone, institution | No |
| Motivation | No |
| Date the image is needed by | No |

If you are signed in, your name and email are filled in for you. A second request for the
same record from the same email address is not accepted while the first is still pending.

## For staff

Administrators review requests at **`/requesttopublish/browse`**. The list shows a count for
each status and can be filtered to pending, approved or rejected requests, sorted and paged.

Open a request to see the requester's details, the record and its digital objects. From
there you can:

- **Approve** it, with notes for the file, such as the credit line or conditions of use.
- **Reject** it, with the reason in the notes.
- **Save** notes without changing the status.

A request starts as **Pending**; approving or rejecting it changes the status. Deleting a
request asks for confirmation first.

Check copyright and any restrictions on the record before approving. The plugin records the
decision; it does not decide whether the institution may grant the permission.

## Statuses

| Status | Meaning |
|---|---|
| Pending | Awaiting review |
| Approved | Permission granted, with the notes recorded |
| Rejected | Permission refused, with the reason recorded |

## Related guides

- [Access requests](access-requests-user-guide.md) - requests to see restricted material,
  which is a different process.
- [Reproduction requests training](training-research-5-reproduction-requests.md) - ordering
  copies through the research portal.
