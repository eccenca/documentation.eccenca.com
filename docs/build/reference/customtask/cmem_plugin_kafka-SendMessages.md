---
title: "Kafka Producer (Send Messages)"
description: "Sends entities, or messages from a dataset, to a Kafka topic (Producer)."
icon: octicons/cross-reference-24
tags:
    - WorkflowTask
    - PythonPlugin
---

# Kafka Producer (Send Messages)

<!-- This file was generated - DO NOT CHANGE IT MANUALLY -->

!!! note inline end "Python Plugin"

    This task is part of the
    [cmem-plugin-kafka](https://pypi.org/project/cmem-plugin-kafka/)
    Python plugin package.

    Install it with cmemc: `cmemc admin workspace python install cmem-plugin-kafka`

    This documentation is based on plugin version 3.5.1.

This workflow operator uses the Kafka Producer API to send
messages to an [Apache Kafka](https://kafka.apache.org/) topic.

By default, each input entity is sent as one message, serialized as JSON with the
entity's URI, schema type and property values; the message key is always empty in
this mode. If a Messages Dataset is configured instead, the input port is replaced
by that dataset, and messages are read from a pre-constructed XML or JSON document
instead of the workflow's entities. This task has no output port: it is a terminal
step and hands nothing on to further operators.

<details>
  <summary>Sample XML format</summary>

  An example XML document is shown below. This document will be sent as two messages
  to the configured topic. Each message is created as a proper XML document. A
  `<Message>` element with more than one child cannot be turned into a single XML
  document; it is skipped, and an error is logged.


```xml
    <?xml version="1.0" encoding="utf-8"?>
    <KafkaMessages>
        <Message>
        <PurchaseOrder OrderDate="1996-04-06">
            <ShipTo country="string">
            <name>string</name>
            </ShipTo>
        </PurchaseOrder>
        </Message>
        <Message>
        <PurchaseOrder OrderDate="1996-04-06">
            <ShipTo country="string">
            <name>string</name>
            </ShipTo>
        </PurchaseOrder>
        </Message>
        <Message key="TestKey" tombstone="true">will be ignored</Message>
    </KafkaMessages>
```

</details>

<details>
  <summary>Sample JSON format</summary>

  An example JSON document is shown below. This document will be sent as two messages
  to the configured topic. Each message is created as a proper JSON document.


```json
[
  {
    "message": {
      "key": "818432-942813-832642-453478",
      "headers": {
        "type": "ADD"
      },
      "content": {
        "location": ["Leipzig"],
        "obstacle": {
          "name": "Iron Bars",
          "order": "1"
        }
      }
    }
  },
  {
    "message": {
      "key": "887428-119918-570674-866526",
      "headers": {
        "type": "REMOVE"
      },
      "content": {
        "comments": "We can pass any json payload here."
      }
    }
  },
  {
    "message": {
      "key": "TestKey",
      "tombstone": true,
      "headers": {
        "h1": "v1",
        "h2": "v2"
      },
      "content": {
        "will_be_ignored": "..."
      }
    }
  }
]
```

</details>



## Parameter

### Messages Dataset

Where do you want to retrieve the messages from? The dropdown lists usable datasets from the current project only. In case you miss your dataset, check for the correct type (XML/JSON) and build project. The messages will be retrieved from the entities if no dataset is provided.

- ID: `message_dataset`
- Datatype: `string`
- Default Value: `None`



### Bootstrap Server

This is URL of one of the Kafka brokers. The task fetches the initial metadata about your Kafka cluster from this URL.

- ID: `bootstrap_servers`
- Datatype: `string`
- Default Value: `None`



### Security Protocol

Which security mechanisms need to be applied to connect? Use PLAINTEXT in case you connect to a plain Kafka, which is available inside your VPN. Use SASL in case you connect to a [confluent.cloud](https://confluent.cloud) cluster (then you also need to specify your SASL credentials in the advanced options section).

- ID: `security_protocol`
- Datatype: `string`
- Default Value: `PLAINTEXT`



### Topic

The name of the category/feed to which the messages will be published. Note that you may create this topic in advance before publishing messages to it. This is especially true for a kafka cluster hosted at [confluent.cloud](https://confluent.cloud).

- ID: `kafka_topic`
- Datatype: `string`
- Default Value: `None`

## Advanced Parameter

### SASL Mechanisms



- ID: `sasl_mechanisms`
- Datatype: `string`
- Default Value: `PLAIN`



### SASL Account

The account identifier for the SASL authentication. In case you are using a [confluent.cloud](https://confluent.cloud) cluster, this is the API key.

- ID: `sasl_username`
- Datatype: `string`
- Default Value: `None`



### SASL Password

The credentials for the SASL Account. In case you are using a [confluent.cloud](https://confluent.cloud) cluster, this is the API secret.

- ID: `sasl_password`
- Datatype: `password`
- Default Value: `None`



### Client Id

An optional identifier of a Kafka client (producer/consumer) that is passed to a Kafka broker with every request. The sole purpose of this is to be able to track the source of requests beyond just ip and port by allowing a logical application name to be included in Kafka logs and monitoring aggregates. When the Client Id field is empty, the plugin defaults to DNS:PROJECT ID:TASK ID.

- ID: `client_id`
- Datatype: `string`
- Default Value: `None`



### Maximum Message Size

The maximum size of a request message in bytes. This is also effectively a cap on the maximum record size. Note that the server has its own cap on record size which may be different from this.

- ID: `message_max_bytes`
- Datatype: `Long`
- Default Value: `1048576`



### Compression Type

The compression type for all data generated by the producer. The default is none (i.e. no compression).

- ID: `compression_type`
- Datatype: `string`
- Default Value: `none`
