"""Seeded multilingual educational modules, quiz bank, scam simulations, and FAQ."""
from __future__ import annotations

MODULES_SEED = [
    {
        "slug": "phishing-links",
        "category": "phishing",
        "display_order": 1,
        "title": {
            "en": "1. Phishing & Suspicious Links",
            "hi": "1. फ़िशिंग और संदिग्ध लिंक",
            "kn": "1. ಫಿಶಿಂಗ್ ಮತ್ತು ಅನುಮಾನಾಸ್ಪದ ಲಿಂಕ್‌ಗಳು",
        },
        "summary": {
            "en": "Learn to spot urgent KYC warnings, fake courier SMS, lookalike URLs, and deceptive job or lottery links.",
            "hi": "तत्काल KYC चेतावनी, नकली कूरियर SMS, मिलते-जुलते URL और फर्जी नौकरी/लॉटरी लिंक पहचानना सीखें।",
            "kn": "ತುರ್ತು KYC ಎಚ್ಚರಿಕೆಗಳು, ನಕಲಿ ಕೊರಿಯರ್ SMS, ನಕಲಿ URL ಗಳು ಮತ್ತು ಮೋಸದ ಉದ್ಯೋಗ/ಲಾಟರಿ ಲಿಂಕ್‌ಗಳನ್ನು ಗುರುತಿಸಿ.",
        },
        "content": {
            "icon": "phishing",
            "explanation": {
                "en": "Phishing attackers send urgent messages pretending to be your bank, electricity board, courier company, or government portal. Their goal is to make you panic and click a lookalike link (such as `sbi-kyc-update.example.invalid`) where they steal your login, card details, or OTP.",
                "hi": "फ़िशिंग हमलावर बैंक, बिजली विभाग, कूरियर या सरकारी पोर्टल बनकर डरावने संदेश भेजते हैं। वे चाहते हैं कि आप घबराकर नकली लिंक पर क्लिक करें और अपना पासवर्ड या OTP डाल दें।",
                "kn": "ಫಿಶಿಂಗ್ ವಂಚಕರು ಬ್ಯಾಂಕ್, ವಿದ್ಯುತ್ ಮಂಡಳಿ ಅಥವಾ ಕೊರಿಯರ್ ಹೆಸರಿನಲ್ಲಿ ತುರ್ತು ಸಂದೇಶ ಕಳುಹಿಸುತ್ತಾರೆ. ನೀವು ಭಯಪಟ್ಟು ನಕಲಿ ಲಿಂಕ್ ಒತ್ತಿ ಪಾಸ್‌ವರ್ಡ್ ಅಥವಾ OTP ನೀಡುವಂತೆ ಮಾಡುವುದು ಅವರ ಉದ್ದೇಶ.",
            },
            "example": {
                "label": "SIMULATED SMS — NOT A REAL MESSAGE",
                "text": "URGENT: Your SampleBank account will be suspended tonight due to incomplete KYC. Verify immediately at http://samplebank-kyc-verify.invalid/login",
                "red_flags": [
                    "Artificial urgency ('suspended tonight')",
                    "Lookalike external domain (.invalid / non-official domain)",
                    "Unsolicited SMS asking to verify KYC via link",
                ],
            },
            "checklist": {
                "en": [
                    "Inspect the full domain name before tapping any link.",
                    "Never log into banking or government services from an SMS/WhatsApp link.",
                    "Verify alerts independently using the official app or printed helpline.",
                    "Check for spelling tricks like `paytm-support-desk.invalid` or `1` replacing `l`.",
                ],
                "hi": [
                    "लिंक दबाने से पहले पूरा डोमेन नाम ध्यान से पढ़ें।",
                    "SMS या WhatsApp लिंक से कभी बैंक लॉगिन न करें।",
                    "आधिकारिक ऐप या बैंक के नंबर से अलग से पुष्टि करें।",
                ],
                "kn": [
                    "ಲಿಂಕ್ ಒತ್ತುವ ಮೊದಲು ಸಂಪೂರ್ಣ ಡೊಮೇನ್ ಹೆಸರನ್ನು ಪರಿಶೀಲಿಸಿ.",
                    "SMS ಅಥವಾ WhatsApp ಲಿಂಕ್ ಮೂಲಕ ಬ್ಯಾಂಕ್ ಲಾಗಿನ್ ಮಾಡಬೇಡಿ.",
                    "ಅಧಿಕೃತ ಆ್ಯಪ್ ಅಥವಾ ಸಹಾಯವಾಣಿ ಮೂಲಕ ಸ್ವತಂತ್ರವಾಗಿ ದೃಢೀಕರಿಸಿ.",
                ],
            },
            "takeaway": {
                "en": "Pause before clicking: urgency + unknown link + sensitive request = high phishing risk.",
                "hi": "क्लिक करने से पहले रुकें: जल्दबाज़ी + अनजान लिंक + निजी जानकारी की मांग = फ़िशिंग का खतरा।",
                "kn": "ಕ್ಲಿಕ್ ಮಾಡುವ ಮೊದಲು ಯೋಚಿಸಿ: ತುರ್ತು ಒತ್ತಡ + ಅಪರಿಚಿತ ಲಿಂಕ್ + ಖಾಸಗಿ ಮಾಹಿತಿ = ಫಿಶಿಂಗ್ ಅಪಾಯ.",
            },
            "mini_quiz": {
                "question": "You get an SMS saying your electricity will be disconnected in 2 hours unless you click a short link and pay Rs. 10 to update your bill. What should you do?",
                "options": {
                    "A": "Click the link quickly and pay Rs. 10 to avoid disconnection.",
                    "B": "Ignore the link and check your bill only inside your official electricity board app or website.",
                    "C": "Forward the link to family members to warn them by clicking it first.",
                    "D": "Reply with your consumer number and UPI PIN.",
                },
                "correct": "B",
                "explanation": "Shortened links + 2-hour disconnection threats are classic phishing hooks. Always verify directly inside the official electricity portal or helpline.",
            },
        },
    },
    {
        "slug": "digital-arrest",
        "category": "digital_arrest",
        "display_order": 2,
        "title": {
            "en": "2. Digital Arrest & Impersonation Scams",
            "hi": "2. डिजिटल अरेस्ट और प्रतिरूपण स्कैम",
            "kn": "2. ಡಿಜಿಟಲ್ ಅರೆಸ್ಟ್ ಮತ್ತು ವೇಷಧಾರಿ ವಂಚನೆ",
        },
        "summary": {
            "en": "Understand why 'Digital Arrest' via video call does not exist in Indian law and how scammers fabricate police/CBI/customs threats.",
            "hi": "जानें कि भारतीय कानून में वीडियो कॉल पर 'डिजिटल अरेस्ट' नहीं होता और ठग नकली पुलिस/CBI बनकर कैसे डराते हैं।",
            "kn": "ಭಾರತೀಯ ಕಾನೂನಿನಲ್ಲಿ ವಿಡಿಯೋ ಕರೆ ಮೂಲಕ 'ಡಿಜಿಟಲ್ ಅರೆಸ್ಟ್' ಇಲ್ಲ ಎಂಬುದನ್ನು ಮತ್ತು ನಕಲಿ ಪೊಲೀಸ್/CBI ಬೆದರಿಕೆಗಳನ್ನು ತಿಳಿಯಿರಿ.",
        },
        "content": {
            "icon": "digital_arrest",
            "explanation": {
                "en": "Scammers call claiming to be from Police, CBI, Customs, TRAI, or Enforcement agencies. They claim an illegal parcel or Aadhaar-linked SIM is tied to money laundering, force you onto a video call dressed in fake uniforms, isolate you from family, and demand money to 'verify' or 'clear' your name. Indian law has NO concept of arresting anyone over a video call.",
                "hi": "ठग पुलिस, CBI, कस्टम या TRAI अधिकारी बनकर कॉल करते हैं। वे झूठे पार्सल या मनी लॉन्ड्रिंग का डर दिखाते हैं, वीडियो कॉल पर बने रहने का दबाव डालते हैं और 'जांच/वेरिफिकेशन' के नाम पर पैसे मांगते हैं। भारत में वीडियो कॉल पर किसी की गिरफ्तारी नहीं होती।",
                "kn": "ವಂಚಕರು ಪೊಲೀಸ್, CBI ಅಥವಾ ಕಸ್ಟಮ್ಸ್ ಅಧಿಕಾರಿಗಳಂತೆ ಕರೆ ಮಾಡಿ ನಕಲಿ ಪಾರ್ಸೆಲ್ ಅಥವಾ ಮನಿ ಲಾಂಡರಿಂಗ್ ಆರೋಪದ ಭಯ ಹುಟ್ಟಿಸುತ್ತಾರೆ. ವಿಡಿಯೋ ಕರೆಯಲ್ಲಿ ಇರಿಸಿ ಹಣ ವರ್ಗಾಯಿಸಲು ಒತ್ತಾಯಿಸುತ್ತಾರೆ. ಭಾರತೀಯ ಕಾನೂನಿನಲ್ಲಿ ವಿಡಿಯೋ ಕರೆ ಬಂಧನವಿಲ್ಲ.",
            },
            "example": {
                "label": "SIMULATED CALL TRANSCRIPT — FICTIONAL",
                "text": "'This is Inspector Verma from Cyber Crime HQ. A courier with illegal items was booked on your Aadhaar. Stay on Skype video call under Digital Arrest and transfer Rs. 45,000 for RBI verification.'",
                "red_flags": [
                    "Claiming 'Digital Arrest' over video call (legally impossible in India)",
                    "Asking you not to talk to family or disconnect the call",
                    "Demanding bank transfer to 'verify' innocence",
                ],
            },
            "checklist": {
                "en": [
                    "Remember: No police, CBI, or court conducts arrests or trials over WhatsApp/Skype video calls.",
                    "Genuine law enforcement never asks you to transfer money to 'verify' your bank account.",
                    "Hang up immediately, talk to a trusted family member, and verify via 1930 or your nearest police station.",
                    "Save the caller's number and screenshot before blocking.",
                ],
                "hi": [
                    "याद रखें: कोई भी पुलिस या अदालत WhatsApp/Skype वीडियो कॉल पर गिरफ्तारी नहीं करती।",
                    "असली अधिकारी खाते की 'जांच' के लिए पैसे ट्रांसफर करने को नहीं कहते।",
                    "तुरंत कॉल काटें, परिवार को बताएं और 1930 या नजदीकी पुलिस स्टेशन से जांच करें।",
                ],
                "kn": [
                    "ನೆನಪಿಡಿ: ಯಾವುದೇ ಪೊಲೀಸ್ ಅಥವಾ ನ್ಯಾಯಾಲಯ WhatsApp/Skype ವಿಡಿಯೋ ಕರೆಯಲ್ಲಿ ಬಂಧಿಸುವುದಿಲ್ಲ.",
                    "ನಿಜವಾದ ಅಧಿಕಾರಿಗಳು ಖಾತೆ ಪರಿಶೀಲನೆಗೆ ಹಣ ಕಳುಹಿಸಲು ಹೇಳುವುದಿಲ್ಲ.",
                    "ತಕ್ಷಣ ಕರೆ ಕತ್ತರಿಸಿ, ಕುಟುಂಬದವರಿಗೆ ತಿಳಿಸಿ ಮತ್ತು 1930 ಗೆ ದೂರು ನೀಡಿ.",
                ],
            },
            "takeaway": {
                "en": "Hang up at once! Real authorities never demand secrecy or verification transfers on video calls.",
                "hi": "तुरंत कॉल काटें! असली अधिकारी वीडियो कॉल पर गोपनीयता या पैसे नहीं मांगते।",
                "kn": "ತಕ್ಷಣ ಕರೆ ನಿಲ್ಲಿಸಿ! ನಿಜವಾದ ಅಧಿಕಾರಿಗಳು ವಿಡಿಯೋ ಕರೆಯಲ್ಲಿ ಹಣ ಕೇಳುವುದಿಲ್ಲ.",
            },
            "mini_quiz": {
                "question": "A uniformed caller on a video app says you are under 'Digital Arrest' for a suspicious parcel and must stay on camera until you transfer funds for inspection. What is true?",
                "options": {
                    "A": "You must stay on the call for 24 hours to obey police procedure.",
                    "B": "You should transfer a small amount first to prove innocence.",
                    "C": "India has no legal concept of Digital Arrest via video call — disconnect immediately and verify via 1930.",
                    "D": "You should share your Aadhaar front and back photos on the call.",
                },
                "correct": "C",
                "explanation": "India has zero legal provision for 'Digital Arrest' via video calls. Disconnecting immediately and reporting on 1930 / cybercrime.gov.in keeps you safe.",
            },
        },
    },
    {
        "slug": "malicious-apks",
        "category": "malicious_apps",
        "display_order": 3,
        "title": {
            "en": "3. Malicious APKs & Unsafe Permissions",
            "hi": "3. खतरनाक APK और असुरक्षित अनुमतियां",
            "kn": "3. ಅಪಾಯಕಾರಿ APK ಮತ್ತು ಅನಗತ್ಯ ಅನುಮತಿಗಳು",
        },
        "summary": {
            "en": "Spot counterfeit banking apps, WhatsApp-forwarded `.apk` files, predatory loan apps, and spyware-like permission abuse.",
            "hi": "WhatsApp पर आने वाली `.apk` फाइलें, नकली बैंकिंग ऐप, संदिग्ध लोन ऐप और अनावश्यक अनुमतियां पहचानें।",
            "kn": "WhatsApp ಮೂಲಕ ಬರುವ `.apk` ಫೈಲ್‌ಗಳು, ನಕಲಿ ಬ್ಯಾಂಕಿಂಗ್ ಆ್ಯಪ್‌ಗಳು, ಸಾಲದ ಆ್ಯಪ್‌ಗಳು ಮತ್ತು ಅನಗತ್ಯ ಅನುಮತಿಗಳನ್ನು ಗುರುತಿಸಿ.",
        },
        "content": {
            "icon": "malicious_apps",
            "explanation": {
                "en": "CERT-In warns citizens against installing `.apk` files shared through messaging apps or unknown links. Malicious apps often disguise themselves as wedding invites, courier trackers, bank KYC updates, or instant loan tools—then ask for SMS (to steal OTPs), Contacts (for extortion), Accessibility (to control your screen), and Call Logs.",
                "hi": "CERT-In अनजान लिंक या WhatsApp से `.apk` ऐप इंस्टॉल न करने की चेतावनी देता है। नकली ऐप शादी के कार्ड, बैंक अपडेट या लोन ऐप बनकर SMS (OTP चुराने के लिए), कॉन्टैक्ट्स और स्क्रीन एक्सेस मांगते हैं।",
                "kn": "ಅಪರಿಚಿತ ಲಿಂಕ್ ಅಥವಾ WhatsApp ಮೂಲಕ ಬರುವ `.apk` ಫೈಲ್‌ಗಳನ್ನು ಇನ್‌ಸ್ಟಾಲ್ ಮಾಡಬಾರದೆಂದು CERT-In ಎಚ್ಚರಿಸುತ್ತದೆ. ನಕಲಿ ಆ್ಯಪ್‌ಗಳು OTP ಕದಿಯಲು SMS, ಸಂಪರ್ಕಗಳು ಮತ್ತು Accessibility ಅನುಮತಿ ಕೇಳುತ್ತವೆ.",
            },
            "example": {
                "label": "SIMULATED APP PERMISSION WARNING",
                "text": "App: 'BrightFlash Torch.apk' (Downloaded from WhatsApp chat). Requests: READ_SMS, READ_CONTACTS, READ_CALL_LOG, BIND_ACCESSIBILITY_SERVICE.",
                "red_flags": [
                    "Installed outside an official app store via `.apk` link",
                    "Flashlight function has zero valid reason to read SMS or contacts",
                    "Accessibility permission can silently read screens or tap buttons",
                ],
            },
            "checklist": {
                "en": [
                    "Download apps only from official app stores and check the verified developer name.",
                    "Reject `.apk` files sent as 'Wedding Card.apk', 'Challan.apk', or 'Bank KYC.apk'.",
                    "Match permissions to purpose: a torch, wallpaper, or PDF reader never needs SMS or Contacts.",
                    "Keep Google Play Protect enabled and review app permissions regularly.",
                ],
                "hi": [
                    "ऐप केवल आधिकारिक स्टोर से डाउनलोड करें और डेवलपर का नाम जांचें।",
                    "`WeddingCard.apk` या `KYC.apk` जैसी फाइलें कभी इंस्टॉल न करें।",
                    "ऐप के काम से अनुमति की तुलना करें: टॉर्च ऐप को SMS की जरूरत नहीं होती।",
                ],
                "kn": [
                    "ಅಧಿಕೃತ ಆ್ಯಪ್ ಸ್ಟೋರ್‌ನಿಂದ ಮಾತ್ರ ಆ್ಯಪ್ ಡೌನ್‌ಲೋಡ್ ಮಾಡಿ.",
                    "`WeddingCard.apk` ಅಥವಾ `BankKYC.apk` ನಂತಹ ಫೈಲ್‌ಗಳನ್ನು ಇನ್‌ಸ್ಟಾಲ್ ಮಾಡಬೇಡಿ.",
                    "ಟಾರ್ಚ್ ಅಥವಾ ವಾಲ್‌ಪೇಪರ್ ಆ್ಯಪ್‌ಗೆ SMS ಅಥವಾ ಸಂಪರ್ಕ ಅನುಮತಿ ಏಕೆ ಬೇಕು ಎಂದು ಪ್ರಶ್ನಿಸಿ.",
                ],
            },
            "takeaway": {
                "en": "Never install APKs sent over chat, and deny any permission unrelated to what the app actually does.",
                "hi": "चैट पर भेजे गए APK कभी इंस्टॉल न करें और अनावश्यक अनुमतियां तुरंत बंद करें।",
                "kn": "ಚಾಟ್‌ನಲ್ಲಿ ಬರುವ APK ಗಳನ್ನು ಇನ್‌ಸ್ಟಾಲ್ ಮಾಡಬೇಡಿ ಮತ್ತು ಅನಗತ್ಯ ಅನುಮತಿಗಳನ್ನು ನಿರಾಕರಿಸಿ.",
            },
            "mini_quiz": {
                "question": "A newly forwarded 'E-Challan_Notice.apk' asks you to enable 'Install unknown apps' and grant SMS & Accessibility access. What is the safest response?",
                "options": {
                    "A": "Enable Unknown Sources just once to see the challan.",
                    "B": "Delete the `.apk` file without installing and check traffic challans only on official Parivahan portals.",
                    "C": "Install it and deny only Camera permission.",
                    "D": "Disable Play Protect so installation succeeds.",
                },
                "correct": "B",
                "explanation": "Fake challan and wedding-invite APKs steal banking OTPs via SMS and Accessibility permissions. Never install APKs from chats.",
            },
        },
    },
    {
        "slug": "otp-upi-fraud",
        "category": "upi_otp",
        "display_order": 4,
        "title": {
            "en": "4. OTP, UPI & Banking Fraud",
            "hi": "4. OTP, UPI और बैंकिंग धोखाधड़ी",
            "kn": "4. OTP, UPI ಮತ್ತು ಬ್ಯಾಂಕಿಂಗ್ ವಂಚನೆ",
        },
        "summary": {
            "en": "Master the golden rule of UPI: you NEVER enter your UPI PIN or scan a QR code to RECEIVE money.",
            "hi": "UPI का सुनहरा नियम सीखें: पैसे प्राप्त करने के लिए कभी UPI PIN दर्ज नहीं करना होता और न ही QR स्कैन करना होता है।",
            "kn": "UPI ನಿಯಮ ತಿಳಿಯಿರಿ: ಹಣ ಪಡೆಯಲು ನೀವು ಎಂದಿಗೂ UPI PIN ನಮೂದಿಸುವುದಿಲ್ಲ ಅಥವಾ QR ಕೋಡ್ ಸ್ಕ್ಯಾನ್ ಮಾಡುವುದಿಲ್ಲ.",
        },
        "content": {
            "icon": "upi_otp",
            "explanation": {
                "en": "Fraudsters exploit marketplace buyers/sellers or pretend to issue cashback refunds. They send a UPI 'Collect Request' or QR code and tell you to enter your UPI PIN to 'accept' payment. Entering a PIN always DEBITS money from your account—never credits it.",
                "hi": "ठग ऑनलाइन सामान खरीदने या रिफंड देने के बहाने UPI कलेक्ट रिक्वेस्ट या QR कोड भेजते हैं। याद रखें: UPI PIN डालने से पैसा हमेशा आपके खाते से कटता है, आता नहीं है।",
                "kn": "ವಂಚಕರು ಹಣ ಕಳುಹಿಸುವ ಅಥವಾ ಕ್ಯಾಶ್‌ಬ್ಯಾಕ್ ನೆಪದಲ್ಲಿ UPI Collect Request ಅಥವಾ QR ಕೋಡ್ ಕಳುಹಿಸುತ್ತಾರೆ. PIN ನಮೂದಿಸಿದರೆ ಹಣ ನಿಮ್ಮ ಖಾತೆಯಿಂದ ಕಡಿತಗೊಳ್ಳುತ್ತದೆ, ಜಮೆಯಾಗುವುದಿಲ್ಲ.",
            },
            "example": {
                "label": "SIMULATED MARKETPLACE CHAT",
                "text": "Buyer: 'I am sending Rs. 5,000 advance for your bicycle. Scan this QR code and enter your UPI PIN to receive the amount into your bank.'",
                "red_flags": [
                    "Claiming PIN entry or QR scan is needed to receive money",
                    "Pressuring you to approve an incoming collect request quickly",
                ],
            },
            "checklist": {
                "en": [
                    "Never share an OTP, ATM PIN, CVV, or UPI PIN with anyone—even callers claiming to be bank staff.",
                    "Understand Collect vs Pay: entering your UPI PIN always sends money OUT.",
                    "Do not install screen-sharing apps (AnyDesk, TeamViewer, etc.) during customer-support calls.",
                    "Check the transaction amount and recipient name before confirming any UPI payment.",
                ],
                "hi": [
                    "OTP, CVV या UPI PIN किसी के साथ साझा न करें—बैंक कर्मचारी बनकर कॉल करने वालों से भी नहीं।",
                    "कस्टमर केयर कॉल पर स्क्रीन-शेयरिंग ऐप कभी इंस्टॉल न करें।",
                    "PIN हमेशा पैसे भेजने के लिए होता है, प्राप्त करने के लिए नहीं।",
                ],
                "kn": [
                    "OTP, CVV ಅಥವಾ UPI PIN ಅನ್ನು ಯಾರೊಂದಿಗೂ ಹಂಚಿಕೊಳ್ಳಬೇಡಿ.",
                    "ಕಸ್ಟಮರ್ ಕೇರ್ ಕರೆಯಲ್ಲಿ ಸ್ಕ್ರೀನ್-ಶೇರಿಂಗ್ ಆ್ಯಪ್ ಇನ್‌ಸ್ಟಾಲ್ ಮಾಡಬೇಡಿ.",
                    "ಹಣ ಸ್ವೀಕರಿಸಲು PIN ಅಗತ್ಯವಿಲ್ಲ; PIN ಹಾಕಿದರೆ ಹಣ ಹೋಗುತ್ತದೆ.",
                ],
            },
            "takeaway": {
                "en": "PIN is only for paying OUT. Receiving money never requires an OTP, PIN, or QR scan.",
                "hi": "PIN केवल पैसे देने के लिए होता है। पैसे पाने के लिए कभी PIN या OTP नहीं लगता।",
                "kn": "PIN ಕೇವಲ ಹಣ ಪಾವತಿಸಲು ಮಾತ್ರ. ಹಣ ಪಡೆಯಲು PIN ಅಥವಾ QR ಸ್ಕ್ಯಾನ್ ಬೇಕಾಗಿಲ್ಲ.",
            },
            "mini_quiz": {
                "question": "A stranger buying your old desk online sends a QR code and tells you to scan it and enter your UPI PIN to receive Rs. 3,000. What happens if you enter the PIN?",
                "options": {
                    "A": "Rs. 3,000 is safely deposited into your bank.",
                    "B": "Money is deducted from YOUR bank account to the scammer.",
                    "C": "Nothing happens until the bank verifies it.",
                    "D": "Your QR code updates your KYC.",
                },
                "correct": "B",
                "explanation": "Entering a UPI PIN authorizes an outgoing payment. Receiving money via UPI is automatic and never requires your PIN.",
            },
        },
    },
    {
        "slug": "social-identity",
        "category": "social_identity",
        "display_order": 5,
        "title": {
            "en": "5. Social Media & Identity Theft",
            "hi": "5. सोशल मीडिया और पहचान की चोरी",
            "kn": "5. ಸಾಮಾಜಿಕ ಮಾಧ್ಯಮ ಮತ್ತು ಗುರುತಿನ ಕಳ್ಳತನ",
        },
        "summary": {
            "en": "Protect yourself from cloned friend profiles, 'emergency money' DMs, deepfake/voice cloning scams, and oversharing personal IDs.",
            "hi": "क्लोन की गई प्रोफाइल, दोस्तों के नाम पर 'आपातकालीन पैसे' मांगने वाले संदेशों और पहचान चोरी से बचें।",
            "kn": "ನಕಲಿ ಸ್ನೇಹಿತರ ಪ್ರೊಫೈಲ್‌ಗಳು, ತುರ್ತು ಹಣದ ಸಂದೇಶಗಳು ಮತ್ತು ವೈಯಕ್ತಿಕ ದಾಖಲೆಗಳ ದುರುಪಯೋಗದಿಂದ ರಕ್ಷಿಸಿಕೊಳ್ಳಿ.",
        },
        "content": {
            "icon": "social_identity",
            "explanation": {
                "en": "Attackers copy profile photos from public social accounts to create lookalike accounts and message contacts asking for urgent medical or travel money. Publicly posted Aadhaar cards, tickets, or birthdates also make impersonation easier.",
                "hi": "ठग आपकी फोटो चुराकर नकली सोशल मीडिया अकाउंट बनाते हैं और आपके दोस्तों से इमरजेंसी बताकर पैसे मांगते हैं। आधार कार्ड या बोर्डिंग पास ऑनलाइन पोस्ट करने से पहचान चोरी का खतरा बढ़ता है।",
                "kn": "ವಂಚಕರು ನಿಮ್ಮ ಫೋಟೋ ಬಳಸಿ ನಕಲಿ ಖಾತೆ ತೆರೆದು ಸ್ನೇಹಿತರಿಗೆ ತುರ್ತು ಹಣ ಕೇಳುವ ಸಂದೇಶ ಕಳುಹಿಸುತ್ತಾರೆ. ಆಧಾರ್ ಅಥವಾ ಟಿಕೆಟ್ ಫೋಟೋ ಹಂಚುವುದರಿಂದ ಗುರುತಿನ ಕಳ್ಳತನ ಸುಲಭವಾಗುತ್ತದೆ.",
            },
            "example": {
                "label": "SIMULATED DM SCENARIO",
                "text": "New account with your friend's photo: 'Hey! My main phone broke and I'm stuck at the clinic. Can you UPI Rs. 4,500 to my cousin's number right now? Will return tonight.'",
                "red_flags": [
                    "Friend messaging from a new/unfamiliar account or number",
                    "Payment requested to a third-party/cousin account",
                    "Urgent emotional pressure preventing a quick phone check",
                ],
            },
            "checklist": {
                "en": [
                    "Call your friend on their previously saved phone number before sending money.",
                    "Keep social media profiles private and limit who sees your friend list and phone number.",
                    "Never upload photos of Aadhaar, PAN, passport, or exam admit cards publicly.",
                    "Report cloned or impersonating accounts immediately inside the platform.",
                ],
                "hi": [
                    "पैसे भेजने से पहले दोस्त के पुराने सेव नंबर पर कॉल करके पुष्टि करें।",
                    "सोशल मीडिया प्रोफाइल प्राइवेट रखें और आधार/पैन फोटो पोस्ट न करें।",
                ],
                "kn": [
                    "ಹಣ ಕಳುಹಿಸುವ ಮೊದಲು ಸ್ನೇಹಿತರ ಹಳೆಯ ಸಂಖ್ಯೆಗೆ ಕರೆ ಮಾಡಿ ಖಚಿತಪಡಿಸಿ.",
                    "ಸಾಮಾಜಿಕ ಖಾತೆಗಳನ್ನು ಖಾಸಗಿಯಾಗಿ ಇರಿಸಿ ಮತ್ತು ಆಧಾರ್/PAN ಫೋಟೋ ಹಂಚಬೇಡಿ.",
                ],
            },
            "takeaway": {
                "en": "Verify 'urgent friend money requests' by voice call on a saved number—never trust a sudden new profile.",
                "hi": "दोस्त की पैसों की मांग की पुष्टि हमेशा पुराने नंबर पर कॉल करके करें।",
                "kn": "ಸ್ನೇಹಿತರ ತುರ್ತು ಹಣದ ವಿನಂತಿಯನ್ನು ಹಳೆಯ ಸಂಖ್ಯೆಗೆ ಕರೆ ಮಾಡಿ ದೃಢೀಕರಿಸಿ.",
            },
            "mini_quiz": {
                "question": "A Facebook/Instagram account using your cousin's photo messages you asking for Rs. 5,000 urgently to a friend's UPI ID. What should you do first?",
                "options": {
                    "A": "Send half immediately and check later.",
                    "B": "Reply on the same chat asking for their date of birth.",
                    "C": "Call your cousin directly on their regular saved phone number to confirm.",
                    "D": "Share your bank balance screenshot.",
                },
                "correct": "C",
                "explanation": "Impersonators control the fake chat, so chatting inside that account proves nothing. Always verify out-of-band on the person's known phone number.",
            },
        },
    },
    {
        "slug": "password-security",
        "category": "passwords",
        "display_order": 6,
        "title": {
            "en": "6. Password Security & Account Protection",
            "hi": "6. पासवर्ड सुरक्षा और अकाउंट संरक्षण",
            "kn": "6. ಪಾಸ್‌ವರ್ಡ್ ಸುರಕ್ಷತೆ ಮತ್ತು ಖಾತೆ ರಕ್ಷಣೆ",
        },
        "summary": {
            "en": "Build strong unique passphrases, turn on 2-Factor Authentication (2FA), and avoid password reuse or public Wi-Fi leaks.",
            "hi": "मजबूत अलग-अलग पासवर्ड बनाएं, टू-फैक्टर ऑथेंटिकेशन (2FA) चालू करें और एक ही पासवर्ड हर जगह उपयोग न करें।",
            "kn": "ಬಲವಾದ ಪಾಸ್‌ವರ್ಡ್‌ಗಳನ್ನು ರಚಿಸಿ, 2FA ಆನ್ ಮಾಡಿ ಮತ್ತು ಒಂದೇ ಪಾಸ್‌ವರ್ಡ್ ಅನ್ನು ಎಲ್ಲೆಡೆ ಬಳಸಬೇಡಿ.",
        },
        "content": {
            "icon": "passwords",
            "explanation": {
                "en": "Using the same short password (like your birthdate or `12345678`) across email, shopping, and banking means one leak compromises everything. A unique passphrase (3–4 unrelated words + numbers/symbols) combined with 2-Factor Authentication blocks most automated account takeovers.",
                "hi": "हर वेबसाइट पर एक ही आसान पासवर्ड रखने से एक डेटा लीक में सभी खाते खतरे में पड़ जाते हैं। मजबूत पासवर्ड और 2FA (टू-फैक्टर ऑथेंटिकेशन) अधिकांश अकाउंट हैकिंग रोकते हैं।",
                "kn": "ಎಲ್ಲಾ ಖಾತೆಗಳಿಗೆ ಒಂದೇ ಸುಲಭ ಪಾಸ್‌ವರ್ಡ್ ಬಳಸಿದರೆ ಒಂದು ಸೋರಿಕೆಯಿಂದ ಎಲ್ಲಾ ಖಾತೆಗಳು ಅಪಾಯಕ್ಕೆ ಸಿಲುಕುತ್ತವೆ. ಬಲವಾದ ಪಾಸ್‌ಫ್ರೇಸ್ ಮತ್ತು 2FA ಖಾತೆಯನ್ನು ರಕ್ಷಿಸುತ್ತವೆ.",
            },
            "example": {
                "label": "PASSWORD COMPARISON",
                "text": "Weak: `rahul1998` or `mobile-number`  |  Strong Passphrase: `River-Mango#74-Cloud!` (unique per critical account + 2FA enabled)",
                "red_flags": [
                    "Reusing the same password across email and banking",
                    "Using phone numbers, names, or `qwerty` patterns",
                    "Keeping 2-Factor Authentication turned off on primary email",
                ],
            },
            "checklist": {
                "en": [
                    "Use a unique, 12+ character passphrase for email, banking, and social accounts.",
                    "Enable Two-Factor Authentication (2FA) via authenticator app or SMS on key accounts.",
                    "Lock your SIM card or avoid unknown public Wi-Fi for banking transactions.",
                    "Never save banking passwords in shared/public computers.",
                ],
                "hi": [
                    "ईमेल और बैंकिंग के लिए कम से कम 12 अक्षरों का अलग पासवर्ड रखें।",
                    "मुख्य खातों में 2FA (टू-फैक्टर ऑथेंटिकेशन) चालू करें।",
                    "सार्वजनिक Wi-Fi या साझा कंप्यूटर पर बैंकिंग लॉगिन न करें।",
                ],
                "kn": [
                    "ಇಮೇಲ್ ಮತ್ತು ಬ್ಯಾಂಕಿಂಗ್‌ಗೆ 12+ ಅಕ್ಷರಗಳ ವಿಶಿಷ್ಟ ಪಾಸ್‌ವರ್ಡ್ ಬಳಸಿ.",
                    "ಪ್ರಮುಖ ಖಾತೆಗಳಲ್ಲಿ 2FA ಸಕ್ರಿಯಗೊಳಿಸಿ.",
                    "ಸಾರ್ವಜನಿಕ Wi-Fi ನಲ್ಲಿ ಬ್ಯಾಂಕಿಂಗ್ ವಹಿವಾಟು ನಡೆಸಬೇಡಿ.",
                ],
            },
            "takeaway": {
                "en": "Strong unique passphrases + 2FA protect your primary email—which protects every other account.",
                "hi": "मजबूत अलग पासवर्ड + 2FA आपके मुख्य ईमेल और अन्य सभी खातों की रक्षा करते हैं।",
                "kn": "ವಿಶಿಷ್ಟ ಪಾಸ್‌ವರ್ಡ್ + 2FA ನಿಮ್ಮ ಇಮೇಲ್ ಮತ್ತು ಉಳಿದ ಖಾತೆಗಳನ್ನು ಸುರಕ್ಷಿತವಾಗಿಡುತ್ತವೆ.",
            },
            "mini_quiz": {
                "question": "Why should your primary email account have both a unique strong password and 2-Factor Authentication (2FA)?",
                "options": {
                    "A": "Because email providers charge fees without 2FA.",
                    "B": "Because attackers who take over your email can reset passwords for banking, shopping, and social accounts.",
                    "C": "Because 2FA deletes spam emails automatically.",
                    "D": "Because 2FA makes Wi-Fi faster.",
                },
                "correct": "B",
                "explanation": "Your primary email receives password-reset links for almost every service. Protecting email with a unique password + 2FA prevents cascading takeovers.",
            },
        },
    },
]

# 18 comprehensive questions (3 per category, spanning beginner / intermediate / advanced)
QUESTIONS_SEED = [
    # --- PHISHING ---
    {
        "module_slug": "phishing-links",
        "category": "phishing",
        "difficulty": "beginner",
        "question": {
            "en": "An SMS claims your bank account will be blocked today unless you click a link to finish KYC. Which red flag appears immediately?",
            "hi": "एक SMS कहता है कि आज KYC न करने पर बैंक खाता बंद हो जाएगा और लिंक देता है। इसमें मुख्य चेतावनी संकेत क्या है?",
            "kn": "ಇಂದು KYC ಮಾಡದಿದ್ದರೆ ಬ್ಯಾಂಕ್ ಖಾತೆ ಬಂದ್ ಆಗುತ್ತದೆ ಎಂದು SMS ಬಂದು ಲಿಂಕ್ ಕೊಡುತ್ತದೆ. ಇದರ ಮುಖ್ಯ ಎಚ್ಚರಿಕೆ ಚಿಹ್ನೆ ಏನು?",
        },
        "options": {
            "en": {"A": "Artificial urgency + threat + unknown link", "B": "The message arrived in the afternoon", "C": "It mentions the word KYC", "D": "It uses uppercase letters only"},
            "hi": {"A": "जल्दबाज़ी का दबाव + धमकी + अनजान लिंक", "B": "संदेश दोपहर में आया", "C": "इसमें KYC शब्द है", "D": "अंग्रेज़ी अक्षर बड़े हैं"},
            "kn": {"A": "ತುರ್ತು ಒತ್ತಡ + ಬೆದರಿಕೆ + ಅಪರಿಚಿತ ಲಿಂಕ್", "B": "ಸಂದೇಶ ಮಧ್ಯಾಹ್ನ ಬಂದಿದೆ", "C": "KYC ಪದ ಇದೆ", "D": "ದೊಡ್ಡ ಅಕ್ಷರಗಳಿವೆ"},
        },
        "correct_option": "A",
        "explanation": {
            "en": "Scammers pair urgency ('blocked today') with fear and an unverified link to force hurried mistakes.",
            "hi": "ठग डर और जल्दबाज़ी ('आज बंद हो जाएगा') के साथ नकली लिंक भेजते हैं ताकि आप बिना सोचे क्लिक करें।",
            "kn": "ವಂಚಕರು ಭಯ ಮತ್ತು ತುರ್ತು ಒತ್ತಡದೊಂದಿಗೆ ನಕಲಿ ಲಿಂಕ್ ಕಳುಹಿಸಿ ತಪ್ಪು ಮಾಡಿಸುತ್ತಾರೆ.",
        },
    },
    {
        "module_slug": "phishing-links",
        "category": "phishing",
        "difficulty": "intermediate",
        "question": {
            "en": "Which domain is most likely a phishing lookalike pretending to be an official Indian government cyber portal?",
            "hi": "इनमें से कौन-सा डोमेन नकली फ़िशिंग वेबसाइट होने की सबसे अधिक संभावना है?",
            "kn": "ಕೆಳಗಿನವುಗಳಲ್ಲಿ ನಕಲಿ ಫಿಶಿಂಗ್ ವೆಬ್‌ಸೈಟ್ ಆಗಿರುವ ಸಾಧ್ಯತೆ ಯಾವುದಕ್ಕೆ ಹೆಚ್ಚು?",
        },
        "options": {
            "en": {"A": "https://cybercrime.gov.in", "B": "https://cybercrime-india-refund-support.example.invalid", "C": "https://cert-in.org.in", "D": "https://rbi.org.in"},
            "hi": {"A": "https://cybercrime.gov.in", "B": "https://cybercrime-india-refund-support.example.invalid", "C": "https://cert-in.org.in", "D": "https://rbi.org.in"},
            "kn": {"A": "https://cybercrime.gov.in", "B": "https://cybercrime-india-refund-support.example.invalid", "C": "https://cert-in.org.in", "D": "https://rbi.org.in"},
        },
        "correct_option": "B",
        "explanation": {
            "en": "Official Indian government portals end in `.gov.in` or `.nic.in` (and CERT-In uses `cert-in.org.in`). Hyphenated lookalike domains hosted elsewhere are deceptive.",
            "hi": "आधिकारिक भारतीय सरकारी वेबसाइट `.gov.in` या `.nic.in` पर समाप्त होती हैं। लंबे मिलते-जुलते डोमेन फर्जी होते हैं।",
            "kn": "ಅಧಿಕೃತ ಭಾರತೀಯ ಸರ್ಕಾರಿ ತಾಣಗಳು `.gov.in` ಅಥವಾ `.nic.in` ನಿಂದ ಕೊನೆಗೊಳ್ಳುತ್ತವೆ.",
        },
    },
    {
        "module_slug": "phishing-links",
        "category": "phishing",
        "difficulty": "advanced",
        "question": {
            "en": "You receive an email with a QR code claiming to be a 'HR Bonus Policy Update' requiring corporate/bank sign-in after scanning. Why do attackers hide links inside QR codes?",
            "hi": "ईमेल में QR कोड भेजकर बोनस अपडेट के लिए लॉगिन करने को कहा जाता है। हमलावर लिंक की जगह QR कोड क्यों छुपाते हैं?",
            "kn": "ಇಮೇಲ್‌ನಲ್ಲಿ QR ಕೋಡ್ ಕಳುಹಿಸಿ ಲಾಗಿನ್ ಮಾಡಲು ಕೇಳುತ್ತಾರೆ. ವಂಚಕರು ಲಿಂಕ್ ಬದಲು QR ಕೋಡ್ ಏಕೆ ಬಳಸುತ್ತಾರೆ?",
        },
        "options": {
            "en": {"A": "QR codes encrypt your password safely.", "B": "QR images bypass text-based email link filters and push the user onto a less-protected mobile browser.", "C": "QR codes cannot open phishing websites.", "D": "QR codes work only on official government portals."},
            "hi": {"A": "QR कोड पासवर्ड को सुरक्षित रखता है।", "B": "QR इमेज ईमेल सुरक्षा फ़िल्टर से बच जाती है और यूज़र को मोबाइल ब्राउज़र पर फर्जी साइट पर ले जाती है।", "C": "QR कोड से फ़िशिंग नहीं हो सकती।", "D": "QR केवल सरकारी साइट पर चलता है।"},
            "kn": {"A": "QR ಕೋಡ್ ಪಾಸ್‌ವರ್ಡ್ ಸುರಕ್ಷಿತಗೊಳಿಸುತ್ತದೆ.", "B": "QR ಚಿತ್ರಗಳು ಇಮೇಲ್ ಫಿಲ್ಟರ್ ತಪ್ಪಿಸಿ ಮೊಬೈಲ್ ಬ್ರೌಸರ್‌ನಲ್ಲಿ ನಕಲಿ ತಾಣ ತೆರೆಯುತ್ತವೆ.", "C": "QR ನಿಂದ ಫಿಶಿಂಗ್ ಸಾಧ್ಯವಿಲ್ಲ.", "D": "QR ಕೇವಲ ಸರ್ಕಾರಿ ತಾಣಗಳಲ್ಲಿ ಕೆಲಸ ಮಾಡುತ್ತದೆ."},
        },
        "correct_option": "B",
        "explanation": {
            "en": "Quishing (QR phishing) disguises malicious URLs inside images so email scanners miss them and victims open them on phones without inspecting the URL.",
            "hi": "क्विशिंग (QR फ़िशिंग) लिंक को इमेज में छुपाती है ताकि ईमेल स्कैनर न पकड़ सकें और उपयोगकर्ता फोन पर URL न देख पाए।",
            "kn": "QR ಫಿಶಿಂಗ್ ಲಿಂಕ್ ಅನ್ನು ಚಿತ್ರದ ಒಳಗೆ ಮರೆಮಾಚುತ್ತದೆ, ಇದರಿಂದ ಫಿಲ್ಟರ್‌ಗಳು ತಪ್ಪಿಸಿಕೊಳ್ಳುತ್ತವೆ.",
        },
    },
    # --- DIGITAL ARREST ---
    {
        "module_slug": "digital-arrest",
        "category": "digital_arrest",
        "difficulty": "beginner",
        "question": {
            "en": "Is 'Digital Arrest' over a WhatsApp or Skype video call recognized as a legal arrest procedure in India?",
            "hi": "क्या भारत में WhatsApp या Skype वीडियो कॉल पर 'डिजिटल अरेस्ट' एक वैध कानूनी प्रक्रिया है?",
            "kn": "ಭಾರತದಲ್ಲಿ WhatsApp ಅಥವಾ Skype ವಿಡಿಯೋ ಕರೆಯಲ್ಲಿ 'ಡಿಜಿಟಲ್ ಅರೆಸ್ಟ್' ಕಾನೂನುಬದ್ಧ ಪ್ರಕ್ರಿಯೆಯೇ?",
        },
        "options": {
            "en": {"A": "Yes, for courier cases only.", "B": "No. India has NO legal concept of arresting someone via a video call.", "C": "Yes, if the caller wears a khaki uniform.", "D": "Only on weekends."},
            "hi": {"A": "हाँ, केवल कूरियर मामलों में।", "B": "नहीं। भारतीय कानून में वीडियो कॉल से गिरफ्तारी का कोई प्रावधान नहीं है।", "C": "हाँ, यदि कॉलर वर्दी पहने हो।", "D": "केवल सप्ताहांत में।"},
            "kn": {"A": "ಹೌದು, ಕೊರಿಯರ್ ಪ್ರಕರಣಗಳಿಗೆ ಮಾತ್ರ.", "B": "ಇಲ್ಲ. ಭಾರತೀಯ ಕಾನೂನಿನಲ್ಲಿ ವಿಡಿಯೋ ಕರೆ ಮೂಲಕ ಬಂಧಿಸುವ ವ್ಯವಸ್ಥೆ ಇಲ್ಲ.", "C": "ಹೌದು, ಸಮವಸ್ತ್ರ ಧರಿಸಿದ್ದರೆ.", "D": "ವಾರಾಂತ್ಯದಲ್ಲಿ ಮಾತ್ರ."},
        },
        "correct_option": "B",
        "explanation": {
            "en": "Indian authorities (I4C / PIB / Cybercrime advisories) clearly state there is NO 'Digital Arrest' in law. Any such video call is an impersonation scam.",
            "hi": "भारत सरकार ने स्पष्ट किया है कि कानून में 'डिजिटल अरेस्ट' नाम की कोई प्रक्रिया नहीं है। ऐसी हर कॉल ठगी है।",
            "kn": "ಭಾರತೀಯ ಕಾನೂನಿನಲ್ಲಿ 'ಡಿಜಿಟಲ್ ಅರೆಸ್ಟ್' ಎಂಬುದೇ ಇಲ್ಲ ಎಂದು ಅಧಿಕೃತವಾಗಿ ತಿಳಿಸಲಾಗಿದೆ.",
        },
    },
    {
        "module_slug": "digital-arrest",
        "category": "digital_arrest",
        "difficulty": "intermediate",
        "question": {
            "en": "A caller claiming to be from Customs/CBI says your Aadhaar is linked to illegal parcels and tells you NOT to inform anyone while transferring money to a 'safe RBI account'. What should you do?",
            "hi": "कस्टम/CBI बनकर कॉल करने वाला कहता है कि किसी को न बताएं और 'RBI सेफ अकाउंट' में पैसे भेजें। आपको क्या करना चाहिए?",
            "kn": "ಕಸ್ಟಮ್ಸ್/CBI ಹೆಸರಿನಲ್ಲಿ ಕರೆ ಮಾಡಿ ಯಾರಿಗೂ ಹೇಳದೆ 'RBI ಸುರಕ್ಷಿತ ಖಾತೆ'ಗೆ ಹಣ ಕಳುಹಿಸಲು ಹೇಳುತ್ತಾರೆ. ಏನು ಮಾಡಬೇಕು?",
        },
        "options": {
            "en": {"A": "Obey silently to avoid embarrassment.", "B": "Transfer half the balance so they pause the case.", "C": "Disconnect immediately, inform family, verify independently, and report via 1930 or cybercrime.gov.in.", "D": "Share your bank statement PDF."},
            "hi": {"A": "चुपचाप बात मान लें।", "B": "आधा पैसा ट्रांसफर कर दें।", "C": "तुरंत कॉल काटें, परिवार को बताएं और 1930 या cybercrime.gov.in पर रिपोर्ट करें।", "D": "बैंक स्टेटमेंट भेज दें।"},
            "kn": {"A": "ಮೌನವಾಗಿ ಒಪ್ಪಿಕೊಳ್ಳಿ.", "B": "ಅರ್ಧ ಹಣ ವರ್ಗಾಯಿಸಿ.", "C": "ತಕ್ಷಣ ಕರೆ ಕತ್ತರಿಸಿ, ಕುಟುಂಬಕ್ಕೆ ತಿಳಿಸಿ ಮತ್ತು 1930 ಅಥವಾ cybercrime.gov.in ಗೆ ದೂರು ನೀಡಿ.", "D": "ಬ್ಯಾಂಕ್ ಸ್ಟೇಟ್‌ಮೆಂಟ್ ಕಳುಹಿಸಿ."},
        },
        "correct_option": "C",
        "explanation": {
            "en": "Scammers isolate victims with secrecy and fear. Law enforcement never asks for money transfers to clear accusations.",
            "hi": "ठग डर और गोपनीयता से शिकार को फंसाते हैं। असली पुलिस कभी खाता सत्यापन के नाम पर पैसे नहीं मांगती।",
            "kn": "ವಂಚಕರು ಭಯ ಮತ್ತು ರಹಸ್ಯದ ಒತ್ತಡ ಹಾಕುತ್ತಾರೆ. ನಿಜವಾದ ಪೊಲೀಸರು ಹಣ ಕೇಳುವುದಿಲ್ಲ.",
        },
    },
    {
        "module_slug": "digital-arrest",
        "category": "digital_arrest",
        "difficulty": "advanced",
        "question": {
            "en": "Why do digital arrest scammers display a fake police-station backdrop, forged arrest warrants with your photo, and ask you to stay on video call overnight?",
            "hi": "डिजिटल अरेस्ट ठग नकली थाने का बैकग्राउंड, फर्जी वारंट और रात भर वीडियो कॉल चालू रखने का दबाव क्यों बनाते हैं?",
            "kn": "ಡಿಜಿಟಲ್ ಅರೆಸ್ಟ್ ವಂಚಕರು ನಕಲಿ ಪೊಲೀಸ್ ಠಾಣೆ ಹಿನ್ನೆಲೆ, ನಕಲಿ ವಾರೆಂಟ್ ತೋರಿಸಿ ರಾತ್ರಿಯಿಡೀ ಕರೆಯಲ್ಲಿ ಇರಲು ಏಕೆ ಹೇಳುತ್ತಾರೆ?",
        },
        "options": {
            "en": {"A": "Because court cameras require 12-hour recording.", "B": "To create psychological exhaustion and block you from checking with family or real police.", "C": "Because video calls automatically freeze bank accounts.", "D": "To comply with TRAI SIM rules."},
            "hi": {"A": "अदालत के नियम के लिए।", "B": "मानसिक थकान पैदा करने और परिवार या असली पुलिस से संपर्क रोकने के लिए।", "C": "वीडियो कॉल से बैंक खाता फ्रीज होता है।", "D": "TRAI के नियम के लिए।"},
            "kn": {"A": "ನ್ಯಾಯಾಲಯದ ನಿಯಮಕ್ಕಾಗಿ.", "B": "ಮಾನಸಿಕ ಒತ್ತಡ ಹೆಚ್ಚಿಸಿ ಕುಟುಂಬ ಅಥವಾ ನಿಜವಾದ ಪೊಲೀಸರನ್ನು ಸಂಪರ್ಕಿಸದಂತೆ ತಡೆಯಲು.", "C": "ವಿಡಿಯೋ ಕರೆಯಿಂದ ಬ್ಯಾಂಕ್ ಖಾತೆ ಫ್ರೀಜ್ ಆಗುತ್ತದೆ.", "D": "TRAI ನಿಯಮಕ್ಕಾಗಿ."},
        },
        "correct_option": "B",
        "explanation": {
            "en": "Continuous surveillance over video prevents victims from speaking to trusted friends, family, or local police who would instantly expose the scam.",
            "hi": "लगातार वीडियो निगरानी से ठग पीड़ित को किसी से सलाह लेने से रोकते हैं ताकि झूठ पकड़ा न जाए।",
            "kn": "ನಿರಂತರ ವಿಡಿಯೋ ಕರೆಯಲ್ಲಿ ಇರಿಸಿ ಬೇರೆಯವರ ಸಲಹೆ ಪಡೆಯದಂತೆ ತಡೆಯುವುದು ವಂಚಕರ ತಂತ್ರ.",
        },
    },
    # --- MALICIOUS APPS ---
    {
        "module_slug": "malicious-apks",
        "category": "malicious_apps",
        "difficulty": "beginner",
        "question": {
            "en": "A simple flashlight app asks for permission to read your SMS messages, contacts, and call logs. Why is this a major warning sign?",
            "hi": "एक साधारण टॉर्च ऐप आपके SMS, कॉन्टैक्ट्स और कॉल लॉग पढ़ने की अनुमति मांगता है। यह चेतावनी संकेत क्यों है?",
            "kn": "ಒಂದು ಸರಳ ಟಾರ್ಚ್ ಆ್ಯಪ್ ನಿಮ್ಮ SMS, ಸಂಪರ್ಕಗಳು ಮತ್ತು ಕರೆ ವಿವರಗಳ ಅನುಮತಿ ಕೇಳುತ್ತದೆ. ಇದು ಏಕೆ ಅಪಾಯಕಾರಿ?",
        },
        "options": {
            "en": {"A": "Flashlights need SMS to adjust screen brightness.", "B": "Those permissions are completely unrelated to a flashlight's function and can expose OTPs and personal contacts.", "C": "Contacts make the LED battery last longer.", "D": "All Android apps require call logs."},
            "hi": {"A": "रोशनी कम-ज्यादा करने के लिए।", "B": "ये अनुमतियां टॉर्च के काम से जुड़ी नहीं हैं और OTP व कॉन्टैक्ट डेटा चुरा सकती हैं।", "C": "बैटरी बचाने के लिए।", "D": "सभी ऐप को कॉल लॉग चाहिए।"},
            "kn": {"A": "ಬೆಳಕನ್ನು ಸರಿಪಡಿಸಲು.", "B": "ಟಾರ್ಚ್ ಕೆಲಸಕ್ಕೆ ಈ ಅನುಮತಿಗಳ ಅಗತ್ಯವೇ ಇಲ್ಲ; ಇವು OTP ಮತ್ತು ಸಂಪರ್ಕಗಳನ್ನು ಕದಿಯಬಹುದು.", "C": "ಬ್ಯಾಟರಿ ಉಳಿಸಲು.", "D": "ಎಲ್ಲಾ ಆ್ಯಪ್‌ಗಳಿಗೂ ಬೇಕು."},
        },
        "correct_option": "B",
        "explanation": {
            "en": "Unnecessary permissions violate least-privilege principles. Reading SMS can capture banking OTPs silently.",
            "hi": "ऐप के कार्य से मेल न खाने वाली अनुमतियां (जैसे SMS) बैंकिंग OTP चुराने के लिए इस्तेमाल हो सकती हैं।",
            "kn": "ಕಾರ್ಯಕ್ಕೆ ಸಂಬಂಧವಿಲ್ಲದ SMS ಮತ್ತು ಸಂಪರ್ಕ ಅನುಮತಿಗಳು OTP ಕಳವಿಗೆ ಕಾರಣವಾಗಬಹುದು.",
        },
    },
    {
        "module_slug": "malicious-apks",
        "category": "malicious_apps",
        "difficulty": "intermediate",
        "question": {
            "en": "Which official advice does CERT-In emphasize regarding untrusted `.apk` installation files?",
            "hi": "अविश्वसनीय `.apk` फाइलों के बारे में CERT-In क्या सलाह देता है?",
            "kn": "ಅಪರಿಚಿತ `.apk` ಫೈಲ್‌ಗಳ ಕುರಿತು CERT-In ಯಾವ ಎಚ್ಚರಿಕೆ ನೀಡುತ್ತದೆ?",
        },
        "options": {
            "en": {"A": "Install APKs sent on WhatsApp if they have a bank icon.", "B": "Avoid downloading untrusted APKs from unverified links/chats and refuse unnecessary permissions.", "C": "Disable Play Protect before updating apps.", "D": "Grant Accessibility permission to every loan app."},
            "hi": {"A": "बैंक का लोगो होने पर WhatsApp APK इंस्टॉल करें।", "B": "अनजान लिंक/चैट से APK डाउनलोड न करें और अनावश्यक अनुमतियां न दें।", "C": "Play Protect बंद कर दें।", "D": "लोन ऐप को Accessibility दें।"},
            "kn": {"A": "ಬ್ಯಾಂಕ್ ಲೋಗೋ ಇದ್ದರೆ ಇನ್‌ಸ್ಟಾಲ್ ಮಾಡಿ.", "B": "ಅಪರಿಚಿತ ಲಿಂಕ್‌ಗಳಿಂದ APK ಡೌನ್‌ಲೋಡ್ ಮಾಡಬೇಡಿ ಮತ್ತು ಅನಗತ್ಯ ಅನುಮತಿ ನೀಡಬೇಡಿ.", "C": "Play Protect ನಿಲ್ಲಿಸಿ.", "D": "ಸಾಲದ ಆ್ಯಪ್‌ಗೆ Accessibility ನೀಡಿ."},
        },
        "correct_option": "B",
        "explanation": {
            "en": "CERT-In repeatedly advises installing apps only from trusted official stores and scrutinizing requested permissions.",
            "hi": "CERT-In केवल आधिकारिक स्टोर से ऐप इंस्टॉल करने और अनुमतियों की जांच करने की सलाह देता है।",
            "kn": "CERT-In ಅಧಿಕೃತ ಸ್ಟೋರ್‌ಗಳಿಂದ ಮಾತ್ರ ಆ್ಯಪ್ ಇನ್‌ಸ್ಟಾಲ್ ಮಾಡಲು ಸಲಹೆ ನೀಡುತ್ತದೆ.",
        },
    },
    {
        "module_slug": "malicious-apks",
        "category": "malicious_apps",
        "difficulty": "advanced",
        "question": {
            "en": "Why can't a basic filename or permission check ALONE prove whether an app is completely safe or malicious?",
            "hi": "केवल फाइल का नाम या अनुमति सूची देखकर यह गारंटी क्यों नहीं दी जा सकती कि कोई ऐप 100% सुरक्षित या मैलवेयर है?",
            "kn": "ಕೇವಲ ಫೈಲ್ ಹೆಸರು ಅಥವಾ ಅನುಮತಿ ಪಟ್ಟಿಯಿಂದ ಒಂದು ಆ್ಯಪ್ ಸಂಪೂರ್ಣ ಸುರಕ್ಷಿತ ಅಥವಾ ಮಾಲ್‌ವೇರ್ ಎಂದು ಏಕೆ ಖಚಿತಪಡಿಸಲಾಗುವುದಿಲ್ಲ?",
        },
        "options": {
            "en": {"A": "Because real malware detection requires deep binary/behavioural analysis; permission rules only flag educational risk indicators.", "B": "Because filenames are always encrypted by Play Store.", "C": "Because safe apps never have names.", "D": "Because permissions apply only to desktop computers."},
            "hi": {"A": "क्योंकि असली मैलवेयर जांच के लिए गहन कोड व व्यवहार विश्लेषण चाहिए; नियम केवल शैक्षणिक जोखिम संकेत दिखाते हैं।", "B": "फाइल नाम हमेशा एन्क्रिप्ट होते हैं।", "C": "सुरक्षित ऐप का नाम नहीं होता।", "D": "अनुमतियां केवल कंप्यूटर पर होती हैं।"},
            "kn": {"A": "ನಿಜವಾದ ಮಾಲ್‌ವೇರ್ ಪತ್ತೆಗೆ ಆಳವಾದ ಕೋಡ್ ವಿಶ್ಲೇಷಣೆ ಬೇಕು; ನಿಯಮಗಳು ಕೇವಲ ಶೈಕ್ಷಣಿಕ ಅಪಾಯ ಸೂಚಿಸುತ್ತವೆ.", "B": "ಫೈಲ್ ಹೆಸರು ಎನ್‌ಕ್ರಿಪ್ಟ್ ಆಗಿರುತ್ತದೆ.", "C": "ಸುರಕ್ಷಿತ ಆ್ಯಪ್‌ಗೆ ಹೆಸರಿಲ್ಲ.", "D": "ಅನುಮತಿ ಕೇವಲ ಕಂಪ್ಯೂಟರ್‌ಗೆ ಮಾತ್ರ."},
        },
        "correct_option": "A",
        "explanation": {
            "en": "Legitimate apps (like messaging apps) also request Contacts/Camera, while clever malware can hide payloads or download code dynamically. Permission checks are a helpful educational risk filter, not a definitive antivirus guarantee.",
            "hi": "सही ऐप भी कुछ अनुमतियां मांगते हैं और चालाक मैलवेयर नाम बदल सकता है। इसलिए नियम-आधारित जांच केवल जागरूकता संकेत देती है, गारंटी नहीं।",
            "kn": "ನೈಜ ಆ್ಯಪ್‌ಗಳಿಗೂ ಕೆಲ ಅನುಮತಿಗಳು ಬೇಕಾಗಬಹುದು. ಆದ್ದರಿಂದ ನಿಯಮ ಆಧಾರಿತ ಪರೀಕ್ಷೆ ಶೈಕ್ಷಣಿಕ ಮಾರ್ಗದರ್ಶಿಯೇ ಹೊರತು ಖಚಿತ ಆಂಟಿವೈರಸ್ ಅಲ್ಲ.",
        },
    },
    # --- OTP / UPI ---
    {
        "module_slug": "otp-upi-fraud",
        "category": "upi_otp",
        "difficulty": "beginner",
        "question": {
            "en": "To RECEIVE money through UPI from someone, what do you need to enter on your phone?",
            "hi": "किसी से UPI के माध्यम से पैसे प्राप्त करने के लिए आपको क्या दर्ज करना होता है?",
            "kn": "ಬೇರೆಯವರಿಂದ UPI ಮೂಲಕ ಹಣ ಪಡೆಯಲು ನೀವು ಏನು ನಮೂದಿಸಬೇಕು?",
        },
        "options": {
            "en": {"A": "Your 6-digit UPI PIN", "B": "Your ATM CVV", "C": "Nothing — receiving UPI money never requires entering your UPI PIN or OTP.", "D": "A barcode screenshot"},
            "hi": {"A": "आपका UPI PIN", "B": "ATM CVV", "C": "कुछ नहीं — पैसे पाने के लिए कभी PIN या OTP नहीं डालना होता।", "D": "बारकोड स्क्रीनशॉट"},
            "kn": {"A": "ನಿಮ್ಮ UPI PIN", "B": "ATM CVV", "C": "ಏನೂ ಇಲ್ಲ — ಹಣ ಪಡೆಯಲು PIN ಅಥವಾ OTP ನಮೂದಿಸುವ ಅಗತ್ಯವಿಲ್ಲ.", "D": "ಬಾರ್‌ಕೋಡ್ ಚಿತ್ರ"},
        },
        "correct_option": "C",
        "explanation": {
            "en": "UPI PIN is strictly an authorization key for outgoing payments (or balance checks), never for incoming credits.",
            "hi": "UPI PIN केवल पैसे भेजने या बैलेंस देखने के लिए होता है, पैसे पाने के लिए कभी नहीं।",
            "kn": "UPI PIN ಕೇವಲ ಹಣ ಕಳುಹಿಸಲು ಮಾತ್ರ, ಹಣ ಪಡೆಯಲು ಅಲ್ಲ.",
        },
    },
    {
        "module_slug": "otp-upi-fraud",
        "category": "upi_otp",
        "difficulty": "intermediate",
        "question": {
            "en": "You searched a delivery helpline on an unverified site and the agent asks you to install a remote-control app ('QuickSupport' / 'AnyDesk') to process a Rs. 299 refund. What is the risk?",
            "hi": "असत्यापित वेबसाइट के कस्टमर केयर एजेंट ने रिफंड के लिए रिमोट-कंट्रोल ऐप (AnyDesk आदि) इंस्टॉल करने को कहा। इसमें क्या खतरा है?",
            "kn": "ನಕಲಿ ಕಸ್ಟಮರ್ ಕೇರ್ ಏಜೆಂಟ್ ಹಣ ವಾಪಸ್ ನೀಡಲು AnyDesk ನಂತಹ ಆ್ಯಪ್ ಇನ್‌ಸ್ಟಾಲ್ ಮಾಡಲು ಹೇಳಿದರೆ ಏನು ಅಪಾಯ?",
        },
        "options": {
            "en": {"A": "They can view your screen, capture OTPs, and trick you into authorizing bank transfers.", "B": "It cleans phone memory.", "C": "It speeds up the bank refund.", "D": "It upgrades your SIM to 5G."},
            "hi": {"A": "वे आपकी स्क्रीन देख सकते हैं, OTP पढ़ सकते हैं और पैसे ट्रांसफर करवा सकते हैं।", "B": "फोन की मेमोरी साफ होती है।", "C": "रिफंड तेज मिलता है।", "D": "सिम 5G हो जाता है।"},
            "kn": {"A": "ಅವರು ನಿಮ್ಮ ಪರದೆ ನೋಡಿ OTP ಕದ್ದು ಹಣ ವರ್ಗಾಯಿಸಬಹುದು.", "B": "ಫೋನ್ ಮೆಮೊರಿ ಸ್ವಚ್ಛವಾಗುತ್ತದೆ.", "C": "ರಿಫಂಡ್ ಬೇಗ ಬರುತ್ತದೆ.", "D": "ಸಿಮ್ 5G ಆಗುತ್ತದೆ."},
        },
        "correct_option": "A",
        "explanation": {
            "en": "Legitimate customer care never asks you to install screen-sharing tools. Screen sharing reveals banking apps and SMS OTP pop-ups live.",
            "hi": "असली कस्टमर केयर कभी स्क्रीन-शेयरिंग ऐप इंस्टॉल नहीं करवाता। इससे आपका OTP और बैंकिंग स्क्रीन दिख जाती है।",
            "kn": "ನಿಜವಾದ ಕಸ್ಟಮರ್ ಕೇರ್ ಸ್ಕ್ರೀನ್-ಶೇರಿಂಗ್ ಆ್ಯಪ್ ಕೇಳುವುದಿಲ್ಲ. ಇದು OTP ಮತ್ತು ಬ್ಯಾಂಕ್ ಮಾಹಿತಿಯನ್ನು ಬಹಿರಂಗಪಡಿಸುತ್ತದೆ.",
        },
    },
    {
        "module_slug": "otp-upi-fraud",
        "category": "upi_otp",
        "difficulty": "advanced",
        "question": {
            "en": "If money is fraudulently debited from your account in India, why is calling 1930 within the 'golden hour' critical?",
            "hi": "भारत में खाते से धोखाधड़ी से पैसे कटने पर पहले घंटे ('गोल्डन आवर') में 1930 पर कॉल करना क्यों जरूरी है?",
            "kn": "ಭಾರತದಲ್ಲಿ ಖಾತೆಯಿಂದ ವಂಚನೆಯಿಂದ ಹಣ ಕಡಿತವಾದ ತಕ್ಷಣ 1930 ಗೆ ಕರೆ ಮಾಡುವುದು ಏಕೆ ಮುಖ್ಯ?",
        },
        "options": {
            "en": {"A": "1930 replaces your SIM card instantly.", "B": "Early reporting allows cyber-police and banks to flag and attempt freezing stolen funds before fraudsters withdraw them.", "C": "1930 gives bonus cashback.", "D": "Banks only accept complaints after 7 days."},
            "hi": {"A": "1930 नया सिम देता है।", "B": "तुरंत शिकायत से साइबर पुलिस और बैंक ठग के पैसे निकालने से पहले खाते में रकम होल्ड/फ्रीज करने की कोशिश कर सकते हैं।", "C": "कैशबैक मिलता है।", "D": "बैंक 7 दिन बाद सुनते हैं।"},
            "kn": {"A": "1930 ಹೊಸ ಸಿಮ್ ನೀಡುತ್ತದೆ.", "B": "ತಕ್ಷಣ ದೂರು ನೀಡುವುದರಿಂದ ವಂಚಕರು ಹಣ ತೆಗೆಯುವ ಮೊದಲೇ ಖಾತೆಯಲ್ಲಿ ಹಣವನ್ನು ಫ್ರೀಜ್ ಮಾಡಲು ಸಹಾಯವಾಗುತ್ತದೆ.", "C": "ಕ್ಯಾಶ್‌ಬ್ಯಾಕ್ ಸಿಗುತ್ತದೆ.", "D": "7 ದಿನದ ನಂತರ ದೂರು ಕೊಡಬೇಕು."},
        },
        "correct_option": "B",
        "explanation": {
            "en": "The Citizen Financial Cyber Fraud Reporting and Management System (1930) works with banks and payment wallets to trace and put holds on fraudulent trails when reported rapidly.",
            "hi": "1930 हेल्पलाइन तुरंत बैंकों के साथ मिलकर संदिग्ध ट्रांजैक्शन को ट्रैक और होल्ड करने में मदद करती है।",
            "kn": "1930 ಸಹಾಯವಾಣಿ ಬ್ಯಾಂಕ್‌ಗಳೊಂದಿಗೆ ತಕ್ಷಣ ಸಮನ್ವಯ ಸಾಧಿಸಿ ವಂಚನೆಯ ಹಣವನ್ನು ತಡೆಹಿಡಿಯಲು ಸಹಾಯ ಮಾಡುತ್ತದೆ.",
        },
    },
    # --- SOCIAL & IDENTITY ---
    {
        "module_slug": "social-identity",
        "category": "social_identity",
        "difficulty": "beginner",
        "question": {
            "en": "Someone sends a message from a brand-new account using your friend's profile photo asking for Rs. 5,000 for a sudden hospital bill. What is the safest first step?",
            "hi": "आपके दोस्त की फोटो लगाकर नए अकाउंट से अचानक अस्पताल के लिए ₹5,000 मांगे जाते हैं। पहला सुरक्षित कदम क्या है?",
            "kn": "ನಿಮ್ಮ ಸ್ನೇಹಿತರ ಫೋಟೋ ಬಳಸಿ ಹೊಸ ಖಾತೆಯಿಂದ ಆಸ್ಪತ್ರೆಗೆ ₹5,000 ತುರ್ತಾಗಿ ಕೇಳಿದರೆ ಮೊದಲ ಸುರಕ್ಷಿತ ಕ್ರಮವೇನು?",
        },
        "options": {
            "en": {"A": "Transfer the money immediately.", "B": "Call your friend directly on their old saved phone number.", "C": "Ask for their UPI ID in the same chat.", "D": "Post the screenshot publicly."},
            "hi": {"A": "तुरंत पैसे भेज दें।", "B": "दोस्त के पुराने सेव किए हुए नंबर पर सीधे कॉल करें।", "C": "उसी चैट में UPI ID मांगें।", "D": "स्क्रीनशॉट पोस्ट करें।"},
            "kn": {"A": "ತಕ್ಷಣ ಹಣ ಕಳುಹಿಸಿ.", "B": "ನಿಮ್ಮಲ್ಲಿ ಸೇವ್ ಇರುವ ಸ್ನೇಹಿತರ ಹಳೆಯ ಸಂಖ್ಯೆಗೆ ಕರೆ ಮಾಡಿ.", "C": "ಅದೇ ಚಾಟ್‌ನಲ್ಲಿ UPI ಕೇಳಿ.", "D": "ಚಿತ್ರ ಪೋಸ್ಟ್ ಮಾಡಿ."},
        },
        "correct_option": "B",
        "explanation": {
            "en": "Out-of-band voice verification using a previously known number quickly exposes cloned-profile scams.",
            "hi": "पहले से सेव नंबर पर कॉल करके बात करने से नकली प्रोफाइल ठगी तुरंत पकड़ी जाती है।",
            "kn": "ಹಿಂದಿನಿಂದ ತಿಳಿದಿರುವ ಸಂಖ್ಯೆಗೆ ಕರೆ ಮಾಡಿ ಖಚಿತಪಡಿಸುವುದು ನಕಲಿ ಪ್ರೊಫೈಲ್ ವಂಚನೆಯನ್ನು ತಡೆಯುತ್ತದೆ.",
        },
    },
    {
        "module_slug": "social-identity",
        "category": "social_identity",
        "difficulty": "intermediate",
        "question": {
            "en": "Why is sharing clear photos of train boarding passes, college ID cards, or Aadhaar cards on public social media risky?",
            "hi": "सोशल मीडिया पर ट्रेन टिकट, कॉलेज ID या आधार कार्ड की स्पष्ट फोटो डालना क्यों जोखिम भरा है?",
            "kn": "ಸಾಮಾಜಿಕ ಜಾಲತಾಣಗಳಲ್ಲಿ ಟಿಕೆಟ್, ಕಾಲೇಜು ID ಅಥವಾ ಆಧಾರ್ ಕಾರ್ಡ್ ಫೋಟೋ ಹಂಚುವುದು ಏಕೆ ಅಪಾಯಕಾರಿ?",
        },
        "options": {
            "en": {"A": "Identity thieves can harvest your full name, DOB, address, and ID numbers for impersonation and targeted phishing.", "B": "It uses too much mobile data.", "C": "It slows down your camera.", "D": "Only airlines can see them."},
            "hi": {"A": "ठग आपका नाम, जन्मतिथि, पता और नंबर चुराकर पहचान चोरी और फ़िशिंग कर सकते हैं।", "B": "डेटा ज्यादा खर्च होता है।", "C": "कैमरा धीमा होता है।", "D": "केवल एयरलाइन देखती है।"},
            "kn": {"A": "ವಂಚಕರು ನಿಮ್ಮ ಹೆಸರು, ಜನ್ಮದಿನಾಂಕ, ವಿಳಾಸ ಮತ್ತು ID ಸಂಖ್ಯೆಯನ್ನು ಬಳಸಿ ಗುರುತಿನ ಕಳ್ಳತನ ಮಾಡಬಹುದು.", "B": "ಹೆಚ್ಚು ಡೇಟಾ ಖರ್ಚಾಗುತ್ತದೆ.", "C": "ಕ್ಯಾಮೆರಾ ನಿಧಾನವಾಗುತ್ತದೆ.", "D": "ಏರ್‌ಲೈನ್ ಮಾತ್ರ ನೋಡುತ್ತದೆ."},
        },
        "correct_option": "A",
        "explanation": {
            "en": "Publicly exposed personal identifiers let scammers craft convincing impersonation calls and account recovery attacks.",
            "hi": "निजी पहचान जानकारी सार्वजनिक होने से ठग असली जैसे दिखने वाले फर्जी कॉल और अकाउंट हैक कर सकते हैं।",
            "kn": "ಸಾರ್ವಜನಿಕವಾಗಿ ಹಂಚಿದ ವೈಯಕ್ತಿಕ ವಿವರಗಳನ್ನು ಬಳಸಿ ವಂಚಕರು ನಂಬಲರ್ಹ ಮೋಸದ ಕರೆಗಳನ್ನು ಮಾಡುತ್ತಾರೆ.",
        },
    },
    {
        "module_slug": "social-identity",
        "category": "social_identity",
        "difficulty": "advanced",
        "question": {
            "en": "A scammer uses a short AI-cloned voice clip from a public reel to call a parent claiming their child met with an accident and needs urgent UPI payment. How can families defend against voice-cloning scams?",
            "hi": "सार्वजनिक वीडियो से आवाज़ कॉपी करके ठग माता-पिता को एक्सीडेंट का झूठा कॉल करता है। परिवार इससे कैसे बच सकते हैं?",
            "kn": "ಸಾರ್ವಜನಿಕ ವಿಡಿಯೋದಿಂದ AI ಧ್ವನಿ ನಕಲು ಮಾಡಿ ಅಪಘಾತದ ಸುಳ್ಳು ಕರೆ ಮಾಡಿದರೆ ಕುಟುಂಬಗಳು ಹೇಗೆ ರಕ್ಷಣೆ ಪಡೆಯಬಹುದು?",
        },
        "options": {
            "en": {"A": "Agree on a private family verification question/codeword and hang up to call the relative directly on their saved number.", "B": "Never answer calls from family.", "C": "Pay first if the voice sounds emotional.", "D": "Share Aadhaar on WhatsApp to confirm."},
            "hi": {"A": "परिवार में एक गुप्त सत्यापन कोडवर्ड तय करें और कॉल काटकर सीधे रिश्तेदार के असली नंबर पर कॉल करें।", "B": "परिवार का कॉल न उठाएं।", "C": "आवाज़ भावुक लगे तो पैसे दें।", "D": "आधार भेजें।"},
            "kn": {"A": "ಕುಟುಂಬದ ರಹಸ್ಯ ಕೋಡ್‌ವರ್ಡ್ ಬಳಸಿ ಮತ್ತು ಕರೆ ಕತ್ತರಿಸಿ ಸಂಬಂಧಿಕರ ನಿಜವಾದ ಸಂಖ್ಯೆಗೆ ಕರೆ ಮಾಡಿ.", "B": "ಕರೆ ಸ್ವೀಕರಿಸಬೇಡಿ.", "C": "ಭಾವುಕ ಧ್ವನಿ ಇದ್ದರೆ ಹಣ ಕೊಡಿ.", "D": "ಆಧಾರ್ ಕಳುಹಿಸಿ."},
        },
        "correct_option": "A",
        "explanation": {
            "en": "Hanging up and calling the loved one on their known number—plus using a shared family safe word—breaks AI voice impersonation instantly.",
            "hi": "कॉल काटकर असली नंबर पर कॉल करना और पारिवारिक कोडवर्ड पूछना AI वॉइस स्कैम को नाकाम करता है।",
            "kn": "ಕರೆ ಕತ್ತರಿಸಿ ತಿಳಿದಿರುವ ಸಂಖ್ಯೆಗೆ ಮರು-ಕರೆ ಮಾಡುವುದು ಮತ್ತು ಕುಟುಂಬದ ಕೋಡ್‌ವರ್ಡ್ ಬಳಸುವುದು AI ಧ್ವನಿ ವಂಚನೆಯನ್ನು ತಡೆಯುತ್ತದೆ.",
        },
    },
    # --- PASSWORDS ---
    {
        "module_slug": "password-security",
        "category": "passwords",
        "difficulty": "beginner",
        "question": {
            "en": "Which of the following is the strongest password habit?",
            "hi": "इनमें से सबसे सुरक्षित पासवर्ड आदत कौन-सी है?",
            "kn": "ಕೆಳಗಿನವುಗಳಲ್ಲಿ ಅತ್ಯಂತ ಸುರಕ್ಷಿತ ಪಾಸ್‌ವರ್ಡ್ ಅಭ್ಯಾಸ ಯಾವುದು?",
        },
        "options": {
            "en": {"A": "Using your phone number everywhere so you never forget", "B": "Using `Password@123` for email and banking", "C": "Using a unique 12+ character passphrase per important account + 2FA", "D": "Writing your PIN on the back of your ATM card"},
            "hi": {"A": "हर जगह अपना मोबाइल नंबर रखना", "B": "सब जगह `Password@123` रखना", "C": "हर जरूरी खाते के लिए अलग 12+ अक्षरों का पासवर्ड + 2FA रखना", "D": "ATM कार्ड पर PIN लिखना"},
            "kn": {"A": "ಎಲ್ಲೆಡೆ ಫೋನ್ ಸಂಖ್ಯೆ ಬಳಸುವುದು", "B": "ಎಲ್ಲೆಡೆ `Password@123` ಬಳಸುವುದು", "C": "ಪ್ರತಿ ಮುಖ್ಯ ಖಾತೆಗೆ 12+ ಅಕ್ಷರಗಳ ವಿಶಿಷ್ಟ ಪಾಸ್‌ವರ್ಡ್ + 2FA ಬಳಸುವುದು", "D": "ATM ಕಾರ್ಡ್ ಮೇಲೆ PIN ಬರೆಯುವುದು"},
        },
        "correct_option": "C",
        "explanation": {
            "en": "Unique long passphrases prevent credential-stuffing attacks across sites, and 2FA stops attackers even if a password leaks.",
            "hi": "अलग और लंबे पासवर्ड एक लीक से दूसरे खाते को बचाते हैं, और 2FA अतिरिक्त सुरक्षा कवच देता है।",
            "kn": "ವಿಶಿಷ್ಟ ದೀರ್ಘ ಪಾಸ್‌ಫ್ರೇಸ್ ಮತ್ತು 2FA ಖಾತೆ ಹ್ಯಾಕಿಂಗ್ ತಡೆಯುತ್ತವೆ.",
        },
    },
    {
        "module_slug": "password-security",
        "category": "passwords",
        "difficulty": "intermediate",
        "question": {
            "en": "What does Two-Factor Authentication (2FA) protect you from?",
            "hi": "टू-फैक्टर ऑथेंटिकेशन (2FA) आपको किससे बचाता है?",
            "kn": "ಟು-ಫ್ಯಾಕ್ಟರ್ ಅಥೆಂಟಿಕೇಶನ್ (2FA) ನಿಮ್ಮನ್ನು ಯಾವುದರಿಂದ ರಕ್ಷಿಸುತ್ತದೆ?",
        },
        "options": {
            "en": {"A": "It prevents anyone from logging in using ONLY a stolen or leaked password.", "B": "It guarantees your phone battery never dies.", "C": "It lets friends share your password safely.", "D": "It disables phishing links automatically."},
            "hi": {"A": "यह केवल चोरी हुए पासवर्ड से किसी को आपके खाते में लॉगिन करने से रोकता है।", "B": "बैटरी बचाता है।", "C": "पासवर्ड शेयर करना आसान बनाता है।", "D": "फ़िशिंग लिंक हटाता है।"},
            "kn": {"A": "ಕದ್ದ ಪಾಸ್‌ವರ್ಡ್ ಮಾತ್ರ ಬಳಸಿ ಬೇರೆಯವರು ಲಾಗಿನ್ ಆಗುವುದನ್ನು ತಡೆಯುತ್ತದೆ.", "B": "ಬ್ಯಾಟರಿ ಉಳಿಸುತ್ತದೆ.", "C": "ಪಾಸ್‌ವರ್ಡ್ ಹಂಚಲು ಸಹಾಯ ಮಾಡುತ್ತದೆ.", "D": "ಲಿಂಕ್ ಅಳಿಸುತ್ತದೆ."},
        },
        "correct_option": "A",
        "explanation": {
            "en": "2FA adds a second verification factor (authenticator app code or security prompt), stopping logins even when a password is compromised.",
            "hi": "2FA दूसरे सुरक्षा चरण की मांग करता है, जिससे पासवर्ड लीक होने पर भी खाता सुरक्षित रहता है।",
            "kn": "ಪಾಸ್‌ವರ್ಡ್ ಸೋರಿಕೆಯಾದರೂ 2FA ಎರಡನೇ ಹಂತದ ರಕ್ಷಣೆ ನೀಡುತ್ತದೆ.",
        },
    },
    {
        "module_slug": "password-security",
        "category": "passwords",
        "difficulty": "advanced",
        "question": {
            "en": "You discover an old shopping site you used in 2022 suffered a data breach. You used the SAME email and password there as on your primary Gmail and banking login. What should you do immediately?",
            "hi": "आपको पता चला कि 2022 की एक पुरानी शॉपिंग साइट का डेटा लीक हुआ है जहाँ आपने वही पासवर्ड डाला था जो ईमेल और बैंक में है। तुरंत क्या करें?",
            "kn": "2022 ರಲ್ಲಿ ಬಳಸಿದ ಹಳೆಯ ಶಾಪಿಂಗ್ ತಾಣದ ಡೇಟಾ ಸೋರಿಕೆಯಾಗಿದೆ, ಅಲ್ಲಿ ನೀವು ನಿಮ್ಮ Gmail ಮತ್ತು ಬ್ಯಾಂಕ್ ಪಾಸ್‌ವರ್ಡ್ ಅನ್ನೇ ಬಳಸಿದ್ದೀರಿ. ತಕ್ಷಣ ಏನು ಮಾಡಬೇಕು?",
        },
        "options": {
            "en": {"A": "Wait until someone withdraws money.", "B": "Change passwords on your email, banking, and other accounts immediately to unique passphrases and enable 2FA.", "C": "Only delete the shopping app icon.", "D": "Reuse the password with one extra digit."},
            "hi": {"A": "पैसे कटने का इंतज़ार करें।", "B": "तुरंत ईमेल, बैंक और अन्य खातों के पासवर्ड बदलकर अलग-अलग रखें और 2FA चालू करें।", "C": "केवल शॉपिंग ऐप हटाएं।", "D": "पासवर्ड के अंत में 1 अंक जोड़ दें।"},
            "kn": {"A": "ಹಣ ಹೋಗುವವರೆಗೆ ಕಾಯಿರಿ.", "B": "ತಕ್ಷಣ ಇಮೇಲ್, ಬ್ಯಾಂಕ್ ಮತ್ತು ಇತರ ಖಾತೆಗಳ ಪಾಸ್‌ವರ್ಡ್ ಬದಲಿಸಿ ವಿಶಿಷ್ಟ ಪಾಸ್‌ವರ್ಡ್ ಮತ್ತು 2FA ಸಕ್ರಿಯಗೊಳಿಸಿ.", "C": "ಆ್ಯಪ್ ಐಕಾನ್ ಅಳಿಸಿ.", "D": "ಒಂದು ಅಂಕಿ ಸೇರಿಸಿ."},
        },
        "correct_option": "B",
        "explanation": {
            "en": "Credential stuffing bots automatically test leaked email/password pairs on banking and email logins. Immediate rotation to unique passwords + 2FA closes the exposure.",
            "hi": "हैकर्स लीक पासवर्ड को ईमेल और बैंकिंग पर ऑटोमैटिक आज़माते हैं। तुरंत सभी खातों में अलग नया पासवर्ड और 2FA लगाएं।",
            "kn": "ಸೋರಿಕೆಯಾದ ಪಾಸ್‌ವರ್ಡ್‌ಗಳನ್ನು ಬ್ಯಾಂಕ್ ಮತ್ತು ಇಮೇಲ್‌ನಲ್ಲಿ ಪರೀಕ್ಷಿಸಲಾಗುತ್ತದೆ. ತಕ್ಷಣ ಪ್ರತ್ಯೇಕ ಪಾಸ್‌ವರ್ಡ್ ಮತ್ತು 2FA ಬಳಸಿ.",
        },
    },
]

SCAM_CHALLENGE_SEED = [
    {
        "id": "scam-1",
        "channel": "SIMULATED SMS — NOT A REAL MESSAGE",
        "sender": "AX-SBKYC-IN",
        "category": "phishing",
        "message": "Your bank account will be blocked today. Click here to complete KYC immediately: http://sample-bank-kyc-update.invalid/verify",
        "correct_label": "Scam",
        "accepted_labels": ["Scam", "Suspicious"],
        "red_flags": [
            "Artificial urgency ('blocked today', 'immediately')",
            "Threat of account suspension",
            "Unverified non-official domain link (.invalid)",
            "Banks never ask customers to complete KYC via random SMS links",
        ],
        "takeaway": "Never click KYC links in SMS. Open your bank's official app directly or visit the branch.",
    },
    {
        "id": "scam-2",
        "channel": "SIMULATED WHATSAPP — NOT A REAL MESSAGE",
        "sender": "Unknown +91-90000-11223",
        "category": "malicious_apps",
        "message": "Hello! You are invited to Sharma family wedding on Sunday. Open this digital invitation card: Wedding_Invite_2026.apk",
        "correct_label": "Scam",
        "accepted_labels": ["Scam"],
        "red_flags": [
            "File ends in `.apk` (an Android application installer), NOT `.pdf` or `.jpg`",
            "Sent from an unknown number",
            "Wedding/challan APK lures install SMS-stealing spyware",
        ],
        "takeaway": "A real invitation card is an image or PDF—never an `.apk` installer file.",
    },
    {
        "id": "scam-3",
        "channel": "SIMULATED OFFICIAL ALERT — NOT A REAL MESSAGE",
        "sender": "GOV-CERTIN-INFO",
        "category": "phishing",
        "message": "Public Advisory: Never share your banking OTP, ATM PIN, or UPI PIN with anyone. Report financial cyber fraud promptly by calling 1930 or visiting https://cybercrime.gov.in.",
        "correct_label": "Safe",
        "accepted_labels": ["Safe"],
        "red_flags": [
            "No red flags — asks for zero personal information",
            "No urgent threat or payment demand",
            "Points strictly to official 1930 helpline and `.gov.in` portal",
        ],
        "takeaway": "Genuine awareness messages remind you of safety rules without demanding clicks, OTPs, or money.",
    },
    {
        "id": "scam-4",
        "channel": "SIMULATED UPI COLLECT REQUEST — NOT A REAL MESSAGE",
        "sender": "OLX-Buyer-Rahul",
        "category": "upi_otp",
        "message": "I am paying you Rs. 4,000 advance. Open your UPI app, tap 'Pay Rs. 4,000' on my collect request and enter your UPI PIN to receive the amount in your account.",
        "correct_label": "Scam",
        "accepted_labels": ["Scam"],
        "red_flags": [
            "Collect request falsely claims entering UPI PIN receives money",
            "UPI PIN is ONLY for debiting (paying) money out of your account",
        ],
        "takeaway": "Decline immediately. You never enter a UPI PIN to receive funds.",
    },
    {
        "id": "scam-5",
        "channel": "SIMULATED CALLER ID / SMS — NOT A REAL MESSAGE",
        "sender": "TRAI-LEGAL-DESK",
        "category": "digital_arrest",
        "message": "Your mobile number will be disconnected in 2 hours due to illegal cases. Press 9 to speak to CBI Inspector for Digital Arrest verification on Skype.",
        "correct_label": "Scam",
        "accepted_labels": ["Scam"],
        "red_flags": [
            "Fake TRAI + CBI escalation threat",
            "2-hour disconnection countdown creates panic",
            "Mentions 'Digital Arrest' on Skype — legally non-existent in India",
        ],
        "takeaway": "Hang up at once. TRAI/Police do not conduct arrests or interrogations via Skype/WhatsApp.",
    },
    {
        "id": "scam-6",
        "channel": "SIMULATED EMAIL — NOT A REAL MESSAGE",
        "sender": "hr-onboarding@workfromhome-fastcash.invalid",
        "category": "phishing",
        "message": "Congratulations! Earn Rs. 5,000/day liking videos from home. Pay a refundable Rs. 1,200 registration fee to unlock VIP tasks.",
        "correct_label": "Scam",
        "accepted_labels": ["Scam"],
        "red_flags": [
            "Unrealistic daily earnings for trivial tasks ('liking videos')",
            "Upfront 'refundable fee' demand (classic task-scam trap)",
            "Suspicious external domain",
        ],
        "takeaway": "Legitimate employers never ask job seekers to pay registration deposits to unlock tasks.",
    },
    {
        "id": "scam-7",
        "channel": "SIMULATED SMS — NOT A REAL MESSAGE",
        "sender": "BANK-TXN-INFO",
        "category": "upi_otp",
        "message": "Your SampleBank statement for November is ready. View it anytime by logging into the official SampleBank mobile app. Do not share OTP with anyone.",
        "correct_label": "Safe",
        "accepted_labels": ["Safe"],
        "red_flags": [
            "Contains NO clickable unknown URL",
            "Does not pressure you or request OTP/KYC credentials",
            "Directs you to open the official app yourself",
        ],
        "takeaway": "Safe informational notifications direct you to open your official app without clickable phishing links.",
    },
    {
        "id": "scam-8",
        "channel": "SIMULATED WHATSAPP — NOT A REAL MESSAGE",
        "sender": "Friend-New-Num",
        "category": "social_identity",
        "message": "Hi, my phone got stolen and this is my temporary number. Please urgently transfer Rs. 6,500 to my hospital nurse's UPI ID, I'll pay you back tomorrow morning!",
        "correct_label": "Suspicious",
        "accepted_labels": ["Suspicious", "Scam"],
        "red_flags": [
            "Unsaved 'temporary number' claiming to be a friend",
            "Asking for urgent payment to a third party's UPI ID",
            "No independent voice confirmation yet",
        ],
        "takeaway": "Treat urgent money requests from 'new numbers' as suspicious until verified via the friend's known number or family.",
    },
]

DIGITAL_ARREST_SCENARIO = {
    "id": "digital-arrest-call",
    "disclaimer": "FICTIONAL EDUCATIONAL SIMULATION — NO REAL POLICE OR ARREST OCCURS VIA VIDEO CALL IN INDIA.",
    "start_node": "call_incoming",
    "nodes": {
        "call_incoming": {
            "speaker": "Simulated Caller (Fictional Scammer)",
            "badge": "UNKNOWN VIDEO CALL — +91-90000-00000",
            "title": "Incoming 'Cyber Crime / CBI' Threat Call",
            "dialogue": (
                "\"Hello! I am Officer Vikram Sharma from Central Cyber Crime & Customs. "
                "A parcel containing illegal passports and banned substances was intercepted at Mumbai Airport "
                "registered with your Aadhaar number. You are now under DIGITAL ARREST. Do NOT disconnect "
                "this video call or speak to anyone in your house, or a local patrol van will arrest you immediately.\""
            ),
            "choices": [
                {
                    "id": "hang_up_verify",
                    "label": "End the call immediately, inform family, and verify via 1930 / official police helpline.",
                    "next": "outcome_optimal",
                    "risk_tag": "SAFE CHOICE",
                },
                {
                    "id": "stay_obey",
                    "label": "Stay on the video call and obey because the caller is wearing a uniform.",
                    "next": "pressure_escalation",
                    "risk_tag": "HIGH PRESSURE TRAP",
                },
                {
                    "id": "share_aadhaar",
                    "label": "Show/share your Aadhaar and bank details to prove you are innocent.",
                    "next": "outcome_identity_leak",
                    "risk_tag": "UNSAFE CHOICE",
                },
            ],
        },
        "pressure_escalation": {
            "speaker": "Simulated Caller (Escalating Fear)",
            "badge": "ACTIVE VIDEO CALL — COERCION STAGE",
            "title": "Demand for 'Verification Fund Transfer'",
            "dialogue": (
                "\"Listen carefully: to clear your bank accounts from this money-laundering investigation, "
                "our Judge has ordered an automated RBI Escrow Verification. Keep your camera ON and transfer "
                "Rs. 50,000 to the Government Verification Account now. It will be refunded in 15 minutes after clearance.\""
            ),
            "choices": [
                {
                    "id": "transfer_money",
                    "label": "Transfer Rs. 50,000 to 'verify' your account and end the trouble.",
                    "next": "outcome_financial_loss",
                    "risk_tag": "SEVERE LOSS",
                },
                {
                    "id": "share_otp_now",
                    "label": "Share bank account info and OTP so they can check your balance.",
                    "next": "outcome_identity_leak",
                    "risk_tag": "SEVERE LOSS",
                },
                {
                    "id": "wake_up_hangup",
                    "label": "Realize India has NO 'Digital Arrest' or verification transfers — hang up immediately and call 1930.",
                    "next": "outcome_recovered",
                    "risk_tag": "SAFE RECOVERY",
                },
            ],
        },
        "outcome_optimal": {
            "terminal": True,
            "status": "safe_mastery",
            "score": 100,
            "title": "Safe Decision! You Defeated the Digital Arrest Scam",
            "summary": (
                "Excellent judgment! You refused panic, disconnected at the very first impersonation attempt, "
                "and sought independent verification through 1930 / local police."
            ),
            "why_safe": [
                "Indian law has NO concept of 'Digital Arrest' over WhatsApp, Skype, or phone video calls.",
                "Uniforms, police backdrops, and PDF warrants over video calls can be easily faked.",
                "Involving family and verifying independently immediately destroys the scammer's isolation tactic.",
            ],
            "next_steps": [
                "Take a screenshot of the caller's number/profile and report on https://cybercrime.gov.in/ (Report Suspect / Cyber Crime).",
                "Warn elderly family members and friends about this exact script.",
            ],
        },
        "outcome_recovered": {
            "terminal": True,
            "status": "recovered",
            "score": 80,
            "title": "Safe Recovery! You Stopped Before Losing Money",
            "summary": (
                "Good recovery! Although staying on the call initially gave the scammer a chance to intimidate you, "
                "you spotted the impossible demand ('transfer money for RBI verification') and hung up before sending funds or OTPs."
            ),
            "why_safe": [
                "No genuine court, RBI desk, or police agency ever asks citizens to transfer money to 'prove innocence'.",
                "Disconnecting even mid-call protects your bank savings and identity.",
            ],
            "next_steps": [
                "Block the caller after saving screenshots of the number and chat.",
                "Call 1930 or report the attempt on https://cybercrime.gov.in/.",
            ],
        },
        "outcome_identity_leak": {
            "terminal": True,
            "status": "compromised",
            "score": 25,
            "title": "High Risk Outcome: Sensitive Identity / Banking Data Exposed",
            "summary": (
                "Sharing Aadhaar numbers, bank account details, or OTPs with an unverified caller gives fraudsters "
                "what they need for unauthorized transactions, SIM/loan fraud, or further blackmail."
            ),
            "why_safe": [
                "Real officers do not verify Aadhaar or banking OTPs on informal video calls.",
                "Never disclose OTPs, PINs, or identity document photos under telephone threats.",
            ],
            "next_steps": [
                "If OTP or banking info was leaked, call your bank's official fraud helpline AND dial 1930 immediately.",
                "Freeze affected cards/netbanking and report at https://cybercrime.gov.in/.",
            ],
        },
        "outcome_financial_loss": {
            "terminal": True,
            "status": "compromised",
            "score": 10,
            "title": "Scam Outcome: Financial Fraud Occurred",
            "summary": (
                "In real life, money sent to a 'verification account' is immediately routed away by fraudsters and never refunded. "
                "Government authorities never demand cash deposits to clear false allegations."
            ),
            "why_safe": [
                "Always remember: Digital Arrest does not exist in Indian law.",
                "Never transfer money out of fear or secrecy demands on a phone/video call.",
            ],
            "next_steps": [
                "In a real incident, stop all communication immediately and dial 1930 within minutes (Golden Hour).",
                "Preserve UTR/transaction ID, bank statements, caller numbers, and file an official complaint at https://cybercrime.gov.in/.",
            ],
        },
    },
}

APP_CHECKER_PRESETS = [
    {
        "id": "preset_flashlight",
        "app_name": "BrightFlash Ultra Torch",
        "developer": "Unknown Developer (torch-helper2026)",
        "category": "flashlight_utility",
        "download_source": "whatsapp_apk",
        "privacy_policy": "missing",
        "permissions": ["camera", "read_sms", "read_contacts", "read_call_log", "accessibility_service"],
        "behaviors": ["asks_disable_play_protect", "hidden_icon_after_install"],
    },
    {
        "id": "preset_loan",
        "app_name": "RupeeExpress 2-Minute Cash",
        "developer": "QuickCash FinSoft (Unverified)",
        "category": "finance_loan",
        "download_source": "third_party_site",
        "privacy_policy": "unclear",
        "permissions": ["read_contacts", "read_sms", "camera", "location_precise", "storage_media"],
        "behaviors": ["harasses_contacts_threat", "mimics_bank_name"],
    },
    {
        "id": "preset_bank_fake",
        "app_name": "SampleBank_KYC_Update_2026.apk",
        "developer": "Support Desk Help",
        "category": "banking",
        "download_source": "sms_link_apk",
        "privacy_policy": "missing",
        "permissions": ["read_sms", "send_sms", "accessibility_service", "install_unknown_apps", "screen_overlay"],
        "behaviors": ["asks_screen_share", "mimics_bank_name", "asks_disable_play_protect"],
    },
    {
        "id": "preset_official",
        "app_name": "BHIM / Official Bank Mobile App",
        "developer": "National Payments Corporation / Verified Bank",
        "category": "banking",
        "download_source": "official_store",
        "privacy_policy": "verified",
        "permissions": ["camera", "location_approx", "notifications"],
        "behaviors": [],
    },
]

FAQ_KNOWLEDGE_BASE = [
    {
        "id": "faq_suspicious_apk",
        "keywords": ["apk", "installed", "suspicious app", "wedding", "challan", "malware", "torch", "flashlight"],
        "question": "What should I do if I installed a suspicious APK?",
        "answer": (
            "1) Turn off Wi-Fi and mobile data (Airplane mode) immediately to stop remote control or data theft. "
            "2) Uninstall the suspicious app from Settings -> Apps (if it blocks uninstalling, revoke Device Admin / Accessibility permission first). "
            "3) From another clean device, change your banking/email passwords and check recent bank transactions. "
            "4) If any money moved or OTPs were exposed, call 1930 immediately, alert your bank, and report on https://cybercrime.gov.in/."
        ),
    },
    {
        "id": "faq_digital_arrest",
        "keywords": ["digital arrest", "police", "cbi", "customs", "skype", "video call", "warrant", "trai", "parcel", "aadhaar"],
        "question": "Someone claiming to be Police/CBI put me on 'Digital Arrest' via video call. Is it real?",
        "answer": (
            "NO — India has NO legal concept of 'Digital Arrest' through a video call. Scammers use fake uniforms and forged warrants to isolate you and demand verification transfers. "
            "Hang up immediately, do NOT send money or share Aadhaar/OTP, inform your family, and report the caller at 1930 or https://cybercrime.gov.in/."
        ),
    },
    {
        "id": "faq_upi_qr",
        "keywords": ["upi", "qr", "pin", "receive money", "collect", "refund", "cashback", "money lost", "debited"],
        "question": "Do I ever need to enter my UPI PIN or scan a QR code to receive money?",
        "answer": (
            "NEVER! Entering your UPI PIN or approving a collect request ALWAYS sends money OUT of your account. "
            "If you already lost money to a UPI or QR scam, stop replying to the caller, call 1930 right away, contact your bank's official helpline to block/freeze, save transaction UTR screenshots, and report on https://cybercrime.gov.in/."
        ),
    },
    {
        "id": "faq_report_1930",
        "keywords": ["1930", "report", "complaint", "helpline", "cybercrime", "police complaint", "lost money", "fraud"],
        "question": "How do I report a cyber scam or financial fraud in India?",
        "answer": (
            "1) Stop communicating with the fraudster and do NOT share any OTP/PIN. "
            "2) Call 1930 immediately for financial cyber fraud (Golden Hour). "
            "3) Contact your bank through its official app or back-of-card helpline. "
            "4) Preserve screenshots, transaction IDs/UTR, caller phone numbers, and chat logs. "
            "5) File a formal complaint on the official National Cyber Crime Reporting Portal: https://cybercrime.gov.in/. "
            "Note: CyberShield guides you to official services and does not file police reports itself."
        ),
    },
    {
        "id": "faq_phishing_link",
        "keywords": ["phishing", "link", "sms", "kyc", "clicked", "email", "lottery", "job"],
        "question": "I clicked a suspicious KYC/phishing link — what now?",
        "answer": (
            "If you only clicked the link and closed it without typing passwords, card numbers, or installing an app: clear browser site data, run a phone security scan, and stay alert. "
            "If you entered passwords or OTPs: immediately change passwords on a clean device, enable 2FA, alert your bank, and call 1930 if any unauthorized debit happens."
        ),
    },
    {
        "id": "faq_certificate",
        "keywords": ["certificate", "quiz", "pass", "unlock", "score", "complete"],
        "question": "How do I earn the CyberShield Certificate of Completion?",
        "answer": (
            "You earn the certificate strictly by completing the learning programme—not just visiting the site: "
            "complete all 6 interactive learning modules, complete the Digital Arrest Scam Simulator, and score at least 70% on the Final Post-Test Assessment while signed in."
        ),
    },
]
