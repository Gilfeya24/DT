# Tree Diagram

```mermaid
flowchart TD
    START["START<br/>Warm opening"] --> A1_OPEN["A1_OPEN<br/>Question"]
    A1_OPEN --> A1_ROUTE{"A1_ROUTE"}
    A1_ROUTE -->|Steady / Stretching| A1_Q_HIGH["A1_Q_HIGH<br/>Question"]
    A1_ROUTE -->|Messy / Draining| A1_Q_LOW["A1_Q_LOW<br/>Question"]
    A1_Q_HIGH --> A1_Q_COMMON["A1_Q_COMMON<br/>Question"]
    A1_Q_LOW --> A1_Q_COMMON
    A1_Q_COMMON --> A1_REFLECT_ROUTE{"A1_REFLECT_ROUTE"}
    A1_REFLECT_ROUTE -->|internal dominant| A1_R_INT["A1_R_INT<br/>Reflection"]
    A1_REFLECT_ROUTE -->|external dominant| A1_R_EXT["A1_R_EXT<br/>Reflection"]
    A1_R_INT --> BRIDGE_1_2["BRIDGE_1_2"]
    A1_R_EXT --> BRIDGE_1_2

    BRIDGE_1_2 --> A2_OPEN["A2_OPEN<br/>Question"]
    A2_OPEN --> A2_ROUTE{"A2_ROUTE"}
    A2_ROUTE -->|giving signals| A2_Q_GIVE["A2_Q_GIVE<br/>Question"]
    A2_ROUTE -->|expecting signals| A2_Q_EXPECT["A2_Q_EXPECT<br/>Question"]
    A2_Q_GIVE --> A2_Q_COMMON["A2_Q_COMMON<br/>Question"]
    A2_Q_EXPECT --> A2_Q_COMMON
    A2_Q_COMMON --> A2_REFLECT_ROUTE{"A2_REFLECT_ROUTE"}
    A2_REFLECT_ROUTE -->|contribution dominant| A2_R_CONTRIB["A2_R_CONTRIB<br/>Reflection"]
    A2_REFLECT_ROUTE -->|entitlement dominant| A2_R_ENTITLE["A2_R_ENTITLE<br/>Reflection"]
    A2_R_CONTRIB --> BRIDGE_2_3["BRIDGE_2_3"]
    A2_R_ENTITLE --> BRIDGE_2_3

    BRIDGE_2_3 --> A3_OPEN["A3_OPEN<br/>Question"]
    A3_OPEN --> A3_ROUTE{"A3_ROUTE"}
    A3_ROUTE -->|self first| A3_Q_SELF["A3_Q_SELF<br/>Question"]
    A3_ROUTE -->|team / colleague / customer| A3_Q_WIDE["A3_Q_WIDE<br/>Question"]
    A3_Q_SELF --> A3_Q_COMMON["A3_Q_COMMON<br/>Question"]
    A3_Q_WIDE --> A3_Q_COMMON
    A3_Q_COMMON --> A3_REFLECT_ROUTE{"A3_REFLECT_ROUTE"}
    A3_REFLECT_ROUTE -->|other dominant| A3_R_OTHER["A3_R_OTHER<br/>Reflection"]
    A3_REFLECT_ROUTE -->|self dominant| A3_R_SELF["A3_R_SELF<br/>Reflection"]
    A3_R_OTHER --> SUMMARY["SUMMARY"]
    A3_R_SELF --> SUMMARY
    SUMMARY --> END["END"]
```
