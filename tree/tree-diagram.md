# Daily Reflection Tree — Visual Diagram

```mermaid
flowchart TD
    START([🟢 START\nGood evening. Let's look at your day.]) --> A1_OPEN

    A1_OPEN[❓ A1_OPEN\nHow would you describe today in one word?\nProductve / Mixed / Tough / Frustrating] --> A1_D1

    A1_D1{🔀 A1_D1\nRoute by answer} 
    A1_D1 -->|Productive or Mixed| A1_Q_AGENCY_H
    A1_D1 -->|Tough or Frustrating| A1_Q_AGENCY_L

    A1_Q_AGENCY_H[❓ A1_Q_AGENCY_H\nWhen something went well, what made it happen?\nI prepared / I adapted / I got lucky / Circumstances] --> A1_D2
    A1_Q_AGENCY_L[❓ A1_Q_AGENCY_L\nWhen things got difficult, what was your first instinct?\nFind control / Wait / Push through / Feel stuck] --> A1_D2

    A1_D2{🔀 A1_D2\nRoute by axis1 signal tally}
    A1_D2 -->|internal ≥ external| A1_R_INT
    A1_D2 -->|external > internal| A1_R_EXT

    A1_R_INT[💡 A1_R_INT\nYou see your hand in what happened today. That's agency.] --> BRIDGE_1_2
    A1_R_EXT[💡 A1_R_EXT\nA tough day pulls attention outward... But you made a call.] --> BRIDGE_1_2

    BRIDGE_1_2[🌉 BRIDGE_1_2\nNow let's shift from how you handled things — to what you gave.] --> A2_OPEN

    A2_OPEN[❓ A2_OPEN\nThink about one interaction today. Giving or expecting?\nHelped someone / Did extra / Wanted recognition / Frustrated others] --> A2_D1

    A2_D1{🔀 A2_D1\nRoute by axis2 signal tally}
    A2_D1 -->|contribution ≥ entitlement| A2_Q_C
    A2_D1 -->|entitlement > contribution| A2_Q_E

    A2_Q_C[❓ A2_Q_C\nYou mentioned contributing. How did that feel?\nEnergizing / Exhausting, hope someone notices / Natural] --> A2_D2
    A2_Q_E[❓ A2_Q_E\nYou mentioned feeling overlooked. What were you hoping for?\nReassurance / For others to step up / To make things better] --> A2_D2

    A2_D2{🔀 A2_D2\nRoute by axis2 signal tally}
    A2_D2 -->|contribution ≥ entitlement| A2_R_CONTRIB
    A2_D2 -->|entitlement > contribution| A2_R_ENTITLE

    A2_R_CONTRIB[💡 A2_R_CONTRIB\nYou leaned into giving today. Discretionary effort builds strong cultures.] --> BRIDGE_2_3
    A2_R_ENTITLE[💡 A2_R_ENTITLE\nIt's natural to track what we are owed... But tallying debts drains fast.] --> BRIDGE_2_3

    BRIDGE_2_3[🌉 BRIDGE_2_3\nFinally, let's step back and look at the scope of your day.] --> A3_OPEN

    A3_OPEN[❓ A3_OPEN\nWhen you think about today's biggest challenge, who comes to mind?\nJust me / My manager / My team / The customer] --> split3

    split3{Initial axis3 signal}
    split3 -->|Just me / My manager| A3_Q_SELF
    split3 -->|My team / Customer| A3_Q_ALTRO

    A3_Q_SELF[❓ A3_Q_SELF\nSince you were focused on your own hurdles, what did that cost you?\nStress / Missed asking for advice / Ignored others' feelings] --> A3_D1
    A3_Q_ALTRO[❓ A3_Q_ALTRO\nHow does their experience change how you see your struggle?\nProblems feel smaller / More purpose / Just more pressure] --> A3_D1

    A3_D1{🔀 A3_D1\nRoute by axis3 signal tally}
    A3_D1 -->|altrocentric ≥ selfcentric| A3_R_ALTRO
    A3_D1 -->|selfcentric > altrocentric| A3_R_SELF

    A3_R_ALTRO[💡 A3_R_ALTRO\nYou kept your eyes on the broader picture today.] --> PRE_SUMMARY_D
    A3_R_SELF[💡 A3_R_SELF\nYour focus was tight today — mostly on your own plate.] --> PRE_SUMMARY_D

    PRE_SUMMARY_D{🔀 PRE_SUMMARY_D\nRoute by axis1 tally}
    PRE_SUMMARY_D -->|internal ≥ external| SUMMARY_VICTOR
    PRE_SUMMARY_D -->|external > internal| SUMMARY_VICTIM

    SUMMARY_VICTOR[📋 SUMMARY_VICTOR\nToday you leaned internal on agency and contribution on orientation...\nWhen we take ownership and orient outwards, we find more satisfaction.] --> END
    SUMMARY_VICTIM[📋 SUMMARY_VICTIM\nToday you leaned external on agency and entitlement on orientation...\nTomorrow is another chance to shift the paradigm.] --> END

    END([🔴 END\nSee you tomorrow.])

    style START fill:#2d6a4f,color:#fff
    style END fill:#c1121f,color:#fff
    style A1_D1 fill:#6c757d,color:#fff
    style A1_D2 fill:#6c757d,color:#fff
    style A2_D1 fill:#6c757d,color:#fff
    style A2_D2 fill:#6c757d,color:#fff
    style A3_D1 fill:#6c757d,color:#fff
    style split3 fill:#6c757d,color:#fff
    style PRE_SUMMARY_D fill:#6c757d,color:#fff
    style A1_R_INT fill:#023e8a,color:#fff
    style A1_R_EXT fill:#023e8a,color:#fff
    style A2_R_CONTRIB fill:#023e8a,color:#fff
    style A2_R_ENTITLE fill:#023e8a,color:#fff
    style A3_R_ALTRO fill:#023e8a,color:#fff
    style A3_R_SELF fill:#023e8a,color:#fff
    style BRIDGE_1_2 fill:#7b2d8b,color:#fff
    style BRIDGE_2_3 fill:#7b2d8b,color:#fff
    style SUMMARY_VICTOR fill:#0077b6,color:#fff
    style SUMMARY_VICTIM fill:#e76f51,color:#fff
```
