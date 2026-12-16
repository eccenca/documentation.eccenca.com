---
title: "Crawl web pages"
description: "Scrape web pages by fetching URLs and following their links."
icon: octicons/cross-reference-24
tags:
    - WorkflowTask
    - PythonPlugin
---

# Crawl web pages

<!-- This file was generated - DO NOT CHANGE IT MANUALLY -->

!!! note inline end "Python Plugin"

    This task is part of the
    [cmem-plugin-scrape](https://pypi.org/project/cmem-plugin-scrape/)
    Python plugin package.

    Install it with cmemc: `cmemc admin workspace python install cmem-plugin-scrape`

    This documentation is based on plugin version 1.0.0.


Fetches web pages and, when asked to, follows their links - so one task covers both
a list of addresses to retrieve and a bounded crawl of a site.

## What flows through the ports

Start URLs are configured on the task, which then starts the workflow; leave that
field empty and they arrive on an input port instead, one per entity. Each fetched
page leaves as an entity carrying the HTML as text, or as a file, depending on the
target mode. The entity's `html` path is what **Extract entities from HTML** reads
by default, so the two connect with nothing to configure.

## Where the task sits

In front of **Extract entities from HTML**, which turns the pages into entities
with CSS or XPath selectors. In file target mode it sits in front of anything that
consumes files, including a task that stores project resources - which is how to
keep the raw pages and re-run an extraction later without fetching the site again.

**No page is rendered.** What a crawl fetches is the markup the server sent, which
for a site that builds its content in the browser with JavaScript can be an empty
shell. For that, and for anything behind a login form or interactive pagination, use
the Apify plugin, which drives a real browser.

## The bounds

Three settings decide how far a run goes, and the defaults are the fetch case:

- **Maximum depth** is 0 by default, so the task fetches exactly the URLs it was
  given. Raise it to follow links.
- **Links are only followed on the hosts the crawl started on.** That is not
  configurable, so a crawl cannot wander onto a site nobody asked it to visit. The
  follow pattern narrows it further.
- **Maximum pages** is a hard stop whatever the depth allows, and **maximum
  duration** is a second one: a run stops when it has spent its budget, waiting
  included. Whichever of the two ends a crawl early says so in the execution report,
  naming how far it got and, for the page limit, how many addresses it left behind.
  Set the duration to 0 to let the page limit be the only bound.

What is crawled and what leaves the task are two different questions. The follow
pattern decides which links are walked; the **emit pattern** decides which of the
fetched pages are handed on. An index page has to be fetched - that is where the
links are - and is rarely what anyone wants downstream, so emitting only the pages
behind it is the usual shape of a crawl. Pages fetched and not emitted are counted
in the execution report rather than disappearing.

## Caveats

- **robots.txt is honoured**, all of it. A site that asks not to be crawled is not
  crawled, and each refused address is reported as a warning. A site that states a
  `Crawl-delay` is waited for that long, which overrides a shorter configured delay
  and is reported once per site; a delay shorter than the configured one does not
  speed the crawl up. The *Ignore robots.txt* switch exists for sites you are
  responsible for, and takes the delay with it - a run that uses it says so in its
  report.
- **Pages are fetched one at a time**, with a delay between them. A crawl of a
  hundred pages therefore takes at least a hundred delays; that is deliberate, and a
  site asking for a longer one makes a run take longer still - the duration budget
  is what bounds it.
- **The timeout is per request rather than per crawl**, and within a request it
  bounds each operation - connecting, and waiting for the next piece of a response -
  rather than the response as a whole. A server feeding bytes slowly is stopped by
  the page size limit, not by the timeout; the run as a whole is stopped by its
  duration budget.
- **The crawler names itself** as `cmem-plugin-scrape/<version> (+https://eccenca.com)`
  on every request, robots.txt included, so a site operator can see who is asking and
  which release. Change it only if a site expects something specific; robots rules
  are matched against whatever it says.
- **A page that cannot be fetched is a warning, not a failure.** Dead links,
  timeouts and oversized documents are normal on a real site. A run in which *no*
  page could be fetched is an error.
- **An address that answers with an error is both.** A 404, a 403 or a 500 is a
  real answer, so the page leaves the task carrying that status, its `html` holding
  whatever the server sent instead of the content - an error page, which the next
  task will find no records in. Each one is also named in the execution report, and
  a run in which every address answered that way still succeeds: which of a list of
  addresses are dead is an answer worth having.
- **Redirects are followed, and the credential is not.** The `url` path holds the
  address the content finally came from, while `requested_url` keeps what was
  asked for. An access token is dropped as soon as a redirect leaves the host it
  was meant for, rather than being handed to wherever the redirect points.
- **The character set comes from the response**, then from the document's own
  declaration, then UTF-8. A site whose declaration is wrong rather than missing
  cannot be read by any of that, and the **encoding** parameter overrides it for the
  whole run. In file target mode nothing is decoded at all, so a page's bytes reach
  the extraction task exactly as the server sent them and the encoding is decided
  there instead - which is the better path when one run spans sites that disagree.


## Parameter

### Start URLs

The addresses to fetch, one per line. Leave this empty to read them from an input port instead, whose entities carry one URL each.

- ID: `start_urls`
- Datatype: `multiline string`
- Default Value: `None`



### Target / Output Mode

In which shape the fetched pages leave this task.

- ID: `target_mode`
- Datatype: `string`
- Default Value: `entities`



### Maximum Depth

How many links deep to follow. At 0 the task fetches exactly the URLs it was given and follows nothing, which is how to use it as a plain fetcher. Links are only followed on the hosts the crawl started on.

- ID: `max_depth`
- Datatype: `Long`
- Default Value: `0`



### Maximum Pages

The hard limit on how many pages one run fetches. It bounds the crawl whatever the depth allows, so a deep setting on a large site stops here rather than when the site does.

- ID: `max_pages`
- Datatype: `Long`
- Default Value: `100`



### Maximum Duration (seconds)

How long one run may spend fetching, waiting included. The crawl stops at this point and reports how far it got, so a large site cannot hold a workflow open indefinitely. Set it to 0 to let the page limit be the only bound.

- ID: `max_duration`
- Datatype: `Long`
- Default Value: `600`



### Delay

Seconds to wait between requests, as a minimum. Pages are fetched one at a time, so this is the load the crawler puts on a site - unless the site's robots.txt asks for a longer pause, which is honoured.

- ID: `delay`
- Datatype: `double`
- Default Value: `0.5`

## Advanced Parameter

### Follow Pattern

A regular expression a link must match to be followed, narrowing the crawl to one section of a site. Left empty, every link on an allowed host is followed. It does not widen the crawl: the host rule applies first.

- ID: `follow_pattern`
- Datatype: `string`
- Default Value: `None`



### Emit Pattern

A regular expression a page's address must match for the page to leave this task. Left empty, every fetched page is emitted. It does not change what is crawled: a page that does not match is still fetched and its links still followed, which is how an index is walked while only the pages behind it are handed on.

- ID: `emit_pattern`
- Datatype: `string`
- Default Value: `None`



### Ignore robots.txt

If enabled, the crawl proceeds where a site's robots.txt asks it not to. Enable it only for a site you are responsible for; every run that does writes a warning into its execution report.

- ID: `ignore_robots`
- Datatype: `boolean`
- Default Value: `false`



### Access token

Sent as `Authorization: Bearer …`, and dropped if a redirect leaves the host it was meant for. Leave empty for public pages, or when an upstream OAuth2 Authentication task supplies the token through the config port.

- ID: `token`
- Datatype: `password`
- Default Value: `None`



### OAuth2 access token

Filled in automatically by an upstream `OAuth2 Authentication` task through the config port, which supplies it as plain text - so unlike *Access token* above, **anything typed here is stored unencrypted** in the task configuration and in a project export.

- ID: `oauth_access_token`
- Datatype: `string`
- Default Value: `None`



### Extra headers

Additional request headers, one `Name: value` per line, for a site wanting an API key header or a tenant selector. The Authorization header is set from the access token and cannot be overridden here.

- ID: `extra_headers`
- Datatype: `multiline string`
- Default Value: `None`



### User agent

How the crawler identifies itself, to a site's logs and to its robots.txt rules. Left empty it names the plugin and the release that is running, which is what a site operator reading their logs needs.

- ID: `user_agent`
- Datatype: `string`
- Default Value: `None`



### Encoding

Reads every page in this character set instead of the one it declares. Needed only for a site whose declaration is wrong, and only used where pages are decoded, which is the 'entities' target mode - in 'file' mode the bytes are handed on exactly as they arrived and the extraction task decides.

- ID: `encoding`
- Datatype: `string`
- Default Value: `None`



### Timeout

Seconds to wait for one page.

- ID: `timeout`
- Datatype: `Long`
- Default Value: `30`



### Maximum Page Size (MB)

A page larger than this is reported and skipped rather than read, which bounds what one response can cost the deployment.

- ID: `max_page_size`
- Datatype: `Long`
- Default Value: `10`



### Input Schema Path / Property

The path the URLs are read from when they arrive on the input port. Change it when the preceding task names that path differently.

- ID: `input_schema_path`
- Datatype: `string`
- Default Value: `url`
