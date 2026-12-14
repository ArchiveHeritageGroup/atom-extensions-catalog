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

Several images can be requested at once through the cart. After sending the request you get an
email that confirms it, and another when staff have decided.

## For staff

Administrators review requests at **`/requesttopublish/browse`**. The list shows a count for
each status and can be filtered to pending, approved or rejected requests, sorted and paged.

Open a request to see the requester's details, the record and its digital objects. From
there you can:

- **Approve** or **reject** it. The requester gets an email with the decision. Type anything they
  must know, such as the credit line or the reason, under *Message to the requester*. Untick
  *Email the decision to the requester* if you have already told them.
- **Decide on a whole submission.** When someone asked for several images at once, tick *Decide on
  all items of this submission together*. They get one email for all of them.
- **Save** admin notes without changing the status. The requester never sees these notes.

A request starts as **Pending**; approving or rejecting it changes the status. Deleting a
request asks for confirmation first.

Check copyright and any restrictions on the record before approving. The plugin records the
decision; it does not decide whether the institution may grant the permission.

If the mail server is busy, the email waits and is sent later. If an email cannot be sent at all, the
page says so: contact the requester yourself.

## Email settings

Go to **Admin > AHG Settings > Email**.

- **Publish Requests**, under *Notification Recipients*: the staff addresses that hear about new
  requests, separated by commas. At first it holds the *New Booking* addresses.
- **Request to Publish Notifications**, under *Notification Settings*: switches all these emails
  on or off.

*Smtp Enabled* must be on as well. If nobody would be told about new requests, the list of
requests shows a warning. Where a site shows codes instead of site names, the emails give only the
reference of each item.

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
