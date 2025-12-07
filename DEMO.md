# FIR-EZ Demo Script

**Target Audience**: Police Officials / Government Stakeholders
**Duration**: 30-60 Seconds

## Phase 1: The Citizen Experience (Frontend)

1.  **Landing Page**
    *   **Action**: Open `http://localhost:3000`.
    *   **Narration**: "This is FIR-EZ, a citizen-centric portal for instant FIR registration."

2.  **Voice Input**
    *   **Action**: Select "Hindi" (or local language) from the dropdown.
    *   **Action**: Click **Start Recording**.
    *   **Voiceover (User)**: "Mera phone MG Road pe chori ho gaya aaj shaam 8 baje." (My phone was stolen at MG Road at 8 PM today.)
    *   **Action**: Click **Stop Recording**.
    *   **Narration**: "The user simply speaks in their native language."

3.  **Submission & Auto-Fill**
    *   **Action**: Click **Submit FIR**.
    *   **Observation**: Show the loading state ("Processing...").
    *   **Narration**: "Our AI instantly transcribes and translates the complaint."

4.  **Confirmation**
    *   **Observation**: Status changes to "Completed". PDF Download link appears.
    *   **Action**: Click **Download PDF** (Mock link).
    *   **Narration**: "Within seconds, a formal FIR is generated."

## Phase 2: The Police Experience (Backend/Dashboard)

1.  **Notification**
    *   **Action**: Show a mock WhatsApp message or Console Log.
    *   **Narration**: "The nearest police station instantly receives a WhatsApp alert with the FIR copy."

2.  **Verification (Optional)**
    *   **Action**: Open the generated PDF (or mock file).
    *   **Observation**: Show the text in both **Hindi** (Original) and **English** (Police Format).
    *   **Narration**: "The officer sees the complaint in both the original language and the official administrative language, ready for validation."

## Key Selling Points
*   **Speed**: < 60 seconds from incident to FIR.
*   **Accessibility**: Voice-first interface for all literacy levels.
*   **Efficiency**: Auto-translation reduces paperwork for officers.
