---
title: "cmemc: Command Group - admin companion"
description: "Export and import the companion conversation history."
icon: material/chat-outline
tags:
  - cmemc
---

# admin companion Command Group

<!-- This file was generated - DO NOT CHANGE IT MANUALLY -->

Export and import the companion conversation history.

This command group consists of commands to backup and restore the conversations users had with the companion.


## admin companion export

Backup the companion conversation history to a ZIP archive.

```shell-session title="Usage"
$ cmemc admin companion export [OPTIONS] [BACKUP_FILE]
```




The backup file is a ZIP archive containing a manifest and one NDJSON file per conversation (the conversation and its messages). It contains the conversations of all users, so store it as carefully as any other personal data.

If no ``BACKUP_FILE`` is given, the file name is created from the current date and the connection name (``{{date}}`-`{{connection}}`.companion.zip`).



??? info "Options"
    ```text

    --replace   Replace existing files. This is a dangerous option, so use it
                with care.
    ```

## admin companion import

Restore the companion conversation history from a ZIP archive.

```shell-session title="Usage"
cmemc admin companion import BACKUP_FILE
```




The backup file is a ZIP archive created with `admin companion export`.

The conversations of the archive are added, and existing conversations with the same ID are replaced. A replaced conversation is reset to its state in the archive: messages added after the backup are lost. There is no confirmation before replacing, so import a backup only to restore the conversation history. Conversations which are not in the archive are kept, so importing a backup never deletes a conversation.


