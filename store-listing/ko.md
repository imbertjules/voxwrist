# Connect IQ Store listing (ko)

## Voxwrist Notes

**Short description**

버튼 두 번으로 손목에서 메모를 받아쓰세요: START, 말하기, START. 메모가 받은편지함으로 전달돼요.

**Long description**

버튼 두 번으로 손목에서 메모를 받아쓰세요: START, 말하기, START. 메모가 받은편지함으로 전달돼요.

Voxwrist Notes는 워치의 마이크로 목소리를 녹음하고, 내 API 키(OpenAI 또는 무료 Groq나 Google Gemini 키)로 텍스트로 변환한 뒤, 워치에 텍스트를 보여 주고 원하는 곳으로 보내 줘요.
• 이메일(기본값): 주소만 입력하면 돼요.
• Notion: 새 페이지(또는 데이터베이스 행).
• Todoist: 새 할 일.
• 기타(링크): 파워 유저용(Zapier, Make, n8n 등).

손목에 맞게 설계했어요. 큰 버튼 하나, 명확한 상태 표시(준비 완료, 녹음 중, 전송 중, 전송됨, 원인과 해결 방법이 있는 오류), 영어와 프랑스어 지원, 키보드 없음, 길게 누르기 없음.
오프라인이어도 걱정 없어요. 메모는 워치에 보관되고(최대 5개), 휴대폰이 다시 연결되면 자동으로 전송돼요.

설정(Garmin Connect 앱 › Connect IQ apps › Voxwrist Notes › 설정): 변환용 키 하나(Groq(무료, console.groq.com), Google Gemini(무료, aistudio.google.com) 또는 OpenAI(오디오 1분당 약 $0.006)), 전송 대상, 이메일 주소 또는 Notion 토큰 + 페이지 링크 또는 Todoist 토큰, 언어, 최대 녹음 시간.

모든 이메일에는 수신 거부 링크가 있어요. 오디오, 텍스트, 키는 Voxwrist 릴레이에 저장되지 않아요. 계정, 광고, 트래커가 없어요.
마이크가 있는 Garmin 워치(Connect IQ 6.0.3 이상)를 Garmin Connect 앱과 페어링해야 해요.

## Voxwrist Ask

**Short description**

손목 위의 AI 음성 어시스턴트: 무엇이든 물어보고, 답을 듣고, 이메일, 캘린더, 날씨까지 확인하세요.

**Long description**

손목 위의 AI 음성 어시스턴트: 무엇이든 물어보고, 답을 듣고, 이메일, 캘린더, 날씨까지 확인하세요.

START를 누르고, 말하고, 다시 START를 누르세요. 답변이 화면에 나타나고 소리 내어 읽어 줘요(OpenAI 또는 Gemini 키 사용 시).

VOXWRIST ASK로 할 수 있는 일
• AI 음성 어시스턴트: 어떤 질문이든 음성으로 물어보고, 화면과 소리로 답을 받아요.
• 실행할 때 보여 주는 일일 브리핑: 설정한 도시의 날씨, 오늘 남은 캘린더 일정, 읽지 않은 이메일 수와 최근 발신자 및 제목.
• 음성 알림: “오후 6시에 폴에게 전화하라고 알려 줘”. 수신 방식은 세 가지예요. 워치만, 워치 + 캘린더 이메일(.ics), 또는 캘린더 이메일만. 알림 이메일 주소는 Garmin Connect에서 설정하며(기본값은 메모 주소) 이메일로 받은 링크로 한 번만 확인하면 돼요. 이메일 모드에서도 음성으로 변경하거나 취소할 수 있어요. 이메일을 보낼 수 없으면 알림은 워치에 남아요. 곧 울릴 알림은 최대 5분 늦어질 수 있는데, 이는 백그라운드 앱에 대한 Garmin의 제한 때문이에요.
• 후속 질문: 같은 말을 반복하지 않고 계속 이어서 물어보세요(“내일은?”).
• 듣고, 생각하고, 말하는 애니메이션 오브: 이름과 색상을 지정할 수 있어요(Aurore, Lagon, Braise).
• 버튼은 최대 2번, 키보드 없음, 길게 누르기 없음.

이메일, 캘린더, 날씨와 함께 사용하세요
선택 설정(Garmin Connect 앱 › Connect IQ apps › Voxwrist Ask › 설정):
• 날씨: 도시를 입력하세요(예: Paris).
• 캘린더: Google 캘린더, iCloud 또는 Outlook 캘린더의 비공개 iCal 링크를 붙여넣으세요.
• 이메일: 주소와 앱 비밀번호(읽기 전용 IMAP 접근). Gmail, iCloud, Yahoo, Orange, Free에서 작동해요. Outlook/Hotmail 메일은 지원되지 않아요.

무료든 유료든, 나만의 AI 키
• Google Gemini: 무료(aistudio.google.com), 답변과 가능한 경우 음성까지 지원.
• Groq: 무료(console.groq.com), 화면 표시 답변.
• OpenAI: 최고의 음성 품질, 하루에 몇 센트 정도.
• Anthropic Claude: 답변용이며, 음성 인식에는 Gemini, Groq 또는 OpenAI 키가 필요해요.
OpenAI 또는 Gemini 키가 없으면 답변은 소리로 읽어 주지 않고 화면에만 표시돼요.

개인정보
• 오디오, 텍스트, 키는 Voxwrist 릴레이에 저장되지 않아요.
• 메일함은 읽기 전용이에요. 알림: 이메일 방식 중 하나를 고르면 알림 텍스트와 시간만 릴레이와 당사의 발송 서비스를 거쳐요. 파일을 열고 확인하지 않는 한 캘린더에는 아무것도 추가되지 않아요.
• 계정 없음, 광고 없음.

마이크가 있는 Garmin 워치를 Garmin Connect 앱과 페어링해야 해요.
