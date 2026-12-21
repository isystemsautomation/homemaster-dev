# Translation register

Every HomeMaster customer document, the language it exists in, and whether that language is up to date with the English.

English is the source. Every document is generated from files in our own repository, and the register records the SHA-256 of those files. A translation records the hash it was made from; when the English source changes, the hash no longer matches and the row says so. That is the whole mechanism — there is no judgement in it, and nothing to remember to update.

Languages tracked: French, German, Italian, Spanish, Romanian, Polish, Dutch. A language with no row for a document has no translation of it yet.

| State | Meaning |
|---|---|
| `source` | the English document — what everything else is compared against |
| `current` | translated from exactly this English source |
| `stale` | the English changed afterwards; the translation needs re-reading |
| `missing` | not translated into this language yet |

## Documents

| Document | Module | Type | Number | Revision | EN source (SHA-256) |
|---|---|---|---|---|---|
| `MiniPLC/datasheet` | MiniPLC | Datasheet | DS-MiniPLC Rev. E | DS-MiniPLC Rev. E · 2026-12-19 · Hardware V1.0 | `227222f61681e6a4…` |
| `MiniPLC/declaration` | MiniPLC | Declaration of Conformity | DoC-MiniPLC-V1.2 | DoC-MiniPLC-V1.2 · 25.07.2026 | `576e2babc1d6153a…` |
| `MiniPLC/manual` | MiniPLC | User Manual | UM-MiniPLC Rev. K | UM-MiniPLC Rev. K · 2026-12-19 | `f8f0416b7931e735…` |
| `MicroPLC/datasheet` | MicroPLC | Datasheet | DS-MicroPLC Rev. D | DS-MicroPLC Rev. D · 2026-12-20 · Hardware V1.0 | `623eec362a0bb208…` |
| `MicroPLC/manual` | MicroPLC | User Manual | UM-MicroPLC Rev. E | UM-MicroPLC Rev. E · 2026-12-21 | `380eb27e91be04c7…` |
| `OpenthermGateway/datasheet` | OpenthermGateway | Datasheet | DS-OpenthermGateway Rev. C | DS-OpenthermGateway Rev. C · 2026-12-21 · Hardware V1.0 | `56ab2f0b60539c23…` |
| `OpenthermGateway/manual` | OpenthermGateway | User Manual | UM-OpenthermGateway Rev. F | UM-OpenthermGateway Rev. F · 2026-12-21 | `017f26f8f8b603ba…` |
| `ALM-173-R1/manual` | ALM-173-R1 | User Manual | UM-ALM-173-R1 |  | `a9cd4532d7fdf021…` |
| `STR-3221-R1/manual` | STR-3221-R1 | User Manual | UM-STR-3221-R1 |  | `7bb57c670c6fa12f…` |
| `AIO-422-R1/manual` | AIO-422-R1 | User Manual | UM-AIO-422-R1 |  | `4a6e75b61ae3ba94…` |
| `DIO-430-R1/manual` | DIO-430-R1 | User Manual | UM-DIO-430-R1 |  | `044b1ca53843d735…` |
| `RGB-621-R1/manual` | RGB-621-R1 | User Manual | UM-RGB-621-R1 |  | `764a6b3fa664ccbd…` |
| `DIM-420-R1/manual` | DIM-420-R1 | User Manual | UM-DIM-420-R1 |  | `bff35a9fe215ff45…` |
| `ENM-223-R1/manual` | ENM-223-R1 | User Manual | UM-ENM-223-R1 |  | `b0fa9d104f3bd535…` |
| `WLD-521-R1/manual` | WLD-521-R1 | User Manual | UM-WLD-521-R1 |  | `b2bae1197b550a94…` |

## Languages

| Document | Language | State | Revision | Note |
|---|---|---|---|---|
| `MiniPLC/datasheet` | French | `current` | DS-MiniPLC Rev. E · 2026-12-19 · Hardware V1.0 |  |
| `MiniPLC/datasheet` | German | `current` | DS-MiniPLC Rev. E · 2026-12-19 · Hardware V1.0 |  |
| `MiniPLC/datasheet` | Italian | `current` | DS-MiniPLC Rev. E · 2026-12-19 · Hardware V1.0 |  |
| `MiniPLC/datasheet` | Spanish | `current` | DS-MiniPLC Rev. E · 2026-12-19 · Hardware V1.0 |  |
| `MiniPLC/datasheet` | Romanian | `current` | DS-MiniPLC Rev. E · 2026-12-19 · Hardware V1.0 |  |
| `MiniPLC/datasheet` | Polish | `current` | DS-MiniPLC Rev. E · 2026-12-19 · Hardware V1.0 |  |
| `MiniPLC/datasheet` | Dutch | `current` | DS-MiniPLC Rev. E · 2026-12-19 · Hardware V1.0 |  |
| `MiniPLC/declaration` | French | `missing` |  |  |
| `MiniPLC/declaration` | German | `missing` |  |  |
| `MiniPLC/declaration` | Italian | `missing` |  |  |
| `MiniPLC/declaration` | Spanish | `missing` |  |  |
| `MiniPLC/declaration` | Romanian | `missing` |  |  |
| `MiniPLC/declaration` | Polish | `missing` |  |  |
| `MiniPLC/declaration` | Dutch | `missing` |  |  |
| `MiniPLC/manual` | French | `stale` | UM-MiniPLC Rev. K · 2026-12-19 | English source changed since 2026-12-19 |
| `MiniPLC/manual` | German | `stale` | UM-MiniPLC Rev. K · 2026-12-19 | English source changed since 2026-12-19 |
| `MiniPLC/manual` | Italian | `stale` | UM-MiniPLC Rev. K · 2026-12-19 | English source changed since 2026-12-19 |
| `MiniPLC/manual` | Spanish | `stale` | UM-MiniPLC Rev. K · 2026-12-19 | English source changed since 2026-12-19 |
| `MiniPLC/manual` | Romanian | `stale` | UM-MiniPLC Rev. K · 2026-12-19 | English source changed since 2026-12-19 |
| `MiniPLC/manual` | Polish | `stale` | UM-MiniPLC Rev. K · 2026-12-19 | English source changed since 2026-12-19 |
| `MiniPLC/manual` | Dutch | `stale` | UM-MiniPLC Rev. K · 2026-12-19 | English source changed since 2026-12-19 |
| `MicroPLC/datasheet` | French | `current` | DS-MicroPLC Rev. D · 2026-12-20 · Hardware V1.0 |  |
| `MicroPLC/datasheet` | German | `current` | DS-MicroPLC Rev. D · 2026-12-20 · Hardware V1.0 |  |
| `MicroPLC/datasheet` | Italian | `current` | DS-MicroPLC Rev. D · 2026-12-20 · Hardware V1.0 |  |
| `MicroPLC/datasheet` | Spanish | `current` | DS-MicroPLC Rev. D · 2026-12-20 · Hardware V1.0 |  |
| `MicroPLC/datasheet` | Romanian | `current` | DS-MicroPLC Rev. D · 2026-12-20 · Hardware V1.0 |  |
| `MicroPLC/datasheet` | Polish | `current` | DS-MicroPLC Rev. D · 2026-12-20 · Hardware V1.0 |  |
| `MicroPLC/datasheet` | Dutch | `current` | DS-MicroPLC Rev. D · 2026-12-20 · Hardware V1.0 |  |
| `MicroPLC/manual` | French | `current` | UM-MicroPLC Rev. E · 2026-12-21 |  |
| `MicroPLC/manual` | German | `current` | UM-MicroPLC Rev. E · 2026-12-21 |  |
| `MicroPLC/manual` | Italian | `current` | UM-MicroPLC Rev. E · 2026-12-21 |  |
| `MicroPLC/manual` | Spanish | `current` | UM-MicroPLC Rev. E · 2026-12-21 |  |
| `MicroPLC/manual` | Romanian | `current` | UM-MicroPLC Rev. E · 2026-12-21 |  |
| `MicroPLC/manual` | Polish | `current` | UM-MicroPLC Rev. E · 2026-12-21 |  |
| `MicroPLC/manual` | Dutch | `current` | UM-MicroPLC Rev. E · 2026-12-21 |  |
| `OpenthermGateway/datasheet` | French | `current` | DS-OpenthermGateway Rev. C · 2026-12-21 · Hardware V1.0 |  |
| `OpenthermGateway/datasheet` | German | `current` | DS-OpenthermGateway Rev. C · 2026-12-21 · Hardware V1.0 |  |
| `OpenthermGateway/datasheet` | Italian | `current` | DS-OpenthermGateway Rev. C · 2026-12-21 · Hardware V1.0 |  |
| `OpenthermGateway/datasheet` | Spanish | `current` | DS-OpenthermGateway Rev. C · 2026-12-21 · Hardware V1.0 |  |
| `OpenthermGateway/datasheet` | Romanian | `current` | DS-OpenthermGateway Rev. C · 2026-12-21 · Hardware V1.0 |  |
| `OpenthermGateway/datasheet` | Polish | `current` | DS-OpenthermGateway Rev. C · 2026-12-21 · Hardware V1.0 |  |
| `OpenthermGateway/datasheet` | Dutch | `current` | DS-OpenthermGateway Rev. C · 2026-12-21 · Hardware V1.0 |  |
| `OpenthermGateway/manual` | French | `current` | UM-OpenthermGateway Rev. F · 2026-12-21 |  |
| `OpenthermGateway/manual` | German | `current` | UM-OpenthermGateway Rev. F · 2026-12-21 |  |
| `OpenthermGateway/manual` | Italian | `current` | UM-OpenthermGateway Rev. F · 2026-12-21 |  |
| `OpenthermGateway/manual` | Spanish | `current` | UM-OpenthermGateway Rev. F · 2026-12-21 |  |
| `OpenthermGateway/manual` | Romanian | `current` | UM-OpenthermGateway Rev. F · 2026-12-21 |  |
| `OpenthermGateway/manual` | Polish | `current` | UM-OpenthermGateway Rev. F · 2026-12-21 |  |
| `OpenthermGateway/manual` | Dutch | `current` | UM-OpenthermGateway Rev. F · 2026-12-21 |  |
| `ALM-173-R1/manual` | French | `missing` |  |  |
| `ALM-173-R1/manual` | German | `missing` |  |  |
| `ALM-173-R1/manual` | Italian | `missing` |  |  |
| `ALM-173-R1/manual` | Spanish | `missing` |  |  |
| `ALM-173-R1/manual` | Romanian | `missing` |  |  |
| `ALM-173-R1/manual` | Polish | `missing` |  |  |
| `ALM-173-R1/manual` | Dutch | `missing` |  |  |
| `STR-3221-R1/manual` | French | `missing` |  |  |
| `STR-3221-R1/manual` | German | `missing` |  |  |
| `STR-3221-R1/manual` | Italian | `missing` |  |  |
| `STR-3221-R1/manual` | Spanish | `missing` |  |  |
| `STR-3221-R1/manual` | Romanian | `missing` |  |  |
| `STR-3221-R1/manual` | Polish | `missing` |  |  |
| `STR-3221-R1/manual` | Dutch | `missing` |  |  |
| `AIO-422-R1/manual` | French | `missing` |  |  |
| `AIO-422-R1/manual` | German | `missing` |  |  |
| `AIO-422-R1/manual` | Italian | `missing` |  |  |
| `AIO-422-R1/manual` | Spanish | `missing` |  |  |
| `AIO-422-R1/manual` | Romanian | `missing` |  |  |
| `AIO-422-R1/manual` | Polish | `missing` |  |  |
| `AIO-422-R1/manual` | Dutch | `missing` |  |  |
| `DIO-430-R1/manual` | French | `missing` |  |  |
| `DIO-430-R1/manual` | German | `missing` |  |  |
| `DIO-430-R1/manual` | Italian | `missing` |  |  |
| `DIO-430-R1/manual` | Spanish | `missing` |  |  |
| `DIO-430-R1/manual` | Romanian | `missing` |  |  |
| `DIO-430-R1/manual` | Polish | `missing` |  |  |
| `DIO-430-R1/manual` | Dutch | `missing` |  |  |
| `RGB-621-R1/manual` | French | `missing` |  |  |
| `RGB-621-R1/manual` | German | `missing` |  |  |
| `RGB-621-R1/manual` | Italian | `missing` |  |  |
| `RGB-621-R1/manual` | Spanish | `missing` |  |  |
| `RGB-621-R1/manual` | Romanian | `missing` |  |  |
| `RGB-621-R1/manual` | Polish | `missing` |  |  |
| `RGB-621-R1/manual` | Dutch | `missing` |  |  |
| `DIM-420-R1/manual` | French | `missing` |  |  |
| `DIM-420-R1/manual` | German | `missing` |  |  |
| `DIM-420-R1/manual` | Italian | `missing` |  |  |
| `DIM-420-R1/manual` | Spanish | `missing` |  |  |
| `DIM-420-R1/manual` | Romanian | `missing` |  |  |
| `DIM-420-R1/manual` | Polish | `missing` |  |  |
| `DIM-420-R1/manual` | Dutch | `missing` |  |  |
| `ENM-223-R1/manual` | French | `missing` |  |  |
| `ENM-223-R1/manual` | German | `missing` |  |  |
| `ENM-223-R1/manual` | Italian | `missing` |  |  |
| `ENM-223-R1/manual` | Spanish | `missing` |  |  |
| `ENM-223-R1/manual` | Romanian | `missing` |  |  |
| `ENM-223-R1/manual` | Polish | `missing` |  |  |
| `ENM-223-R1/manual` | Dutch | `missing` |  |  |
| `WLD-521-R1/manual` | French | `missing` |  |  |
| `WLD-521-R1/manual` | German | `missing` |  |  |
| `WLD-521-R1/manual` | Italian | `missing` |  |  |
| `WLD-521-R1/manual` | Spanish | `missing` |  |  |
| `WLD-521-R1/manual` | Romanian | `missing` |  |  |
| `WLD-521-R1/manual` | Polish | `missing` |  |  |
| `WLD-521-R1/manual` | Dutch | `missing` |  |  |

Generated by `tools/translation_register.py`. Do not edit by hand.
