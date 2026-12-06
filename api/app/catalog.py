from typing import TypedDict

from sqlalchemy import select
from sqlalchemy.orm import Session

from app.models import Subject, Topic


class SubjectSeed(TypedDict):
    slug: str
    title: str
    category: str
    icon: str
    description: str
    topics: tuple[str, ...]


CURRICULUM: tuple[SubjectSeed, ...] = (
    {
        "slug": "human-biology",
        "title": "Human Biology",
        "category": "basic-sciences",
        "icon": "cell",
        "description": "Explore cells, genetics, human development, and the foundations of life.",
        "topics": ("Cell structure and function", "Genetics and inheritance", "Molecular biology", "Human growth and development", "Homeostasis"),
    },
    {
        "slug": "anatomy",
        "title": "Anatomy",
        "category": "basic-sciences",
        "icon": "anatomy",
        "description": "Study the structure of the human body, from tissues to organ systems.",
        "topics": ("Anatomical terminology", "Musculoskeletal anatomy", "Neuroanatomy", "Cardiovascular anatomy", "Head and neck anatomy", "Clinical anatomy"),
    },
    {
        "slug": "physiology",
        "title": "Physiology",
        "category": "basic-sciences",
        "icon": "pulse",
        "description": "Understand how cells, organs, and systems function together.",
        "topics": ("Cell physiology", "Cardiovascular physiology", "Respiratory physiology", "Renal physiology", "Endocrine physiology", "Fluid and electrolyte balance"),
    },
    {
        "slug": "biochemistry-nutrition",
        "title": "Biochemistry & Nutrition",
        "category": "basic-sciences",
        "icon": "molecule",
        "description": "Learn metabolism, enzymes, nutrients, and their roles in health.",
        "topics": ("Carbohydrate metabolism", "Protein and lipid metabolism", "Enzymes", "Vitamins and minerals", "Clinical nutrition"),
    },
    {
        "slug": "histology-embryology",
        "title": "Histology & Embryology",
        "category": "basic-sciences",
        "icon": "layers",
        "description": "Connect microscopic tissue structure with human development.",
        "topics": ("Basic tissue types", "Organ histology", "Fertilization", "Embryonic development", "Congenital development"),
    },
    {
        "slug": "pathology",
        "title": "Pathology",
        "category": "disease-sciences",
        "icon": "microscope",
        "description": "Study disease mechanisms, tissue changes, and systemic pathology.",
        "topics": ("Cell injury", "Inflammation and repair", "Hemodynamic disorders", "Neoplasia", "Systemic pathology", "Hematopathology"),
    },
    {
        "slug": "microbiology-immunology",
        "title": "Microbiology & Immunology",
        "category": "disease-sciences",
        "icon": "microbe",
        "description": "Explore pathogens, host defenses, vaccines, and infection prevention.",
        "topics": ("Bacteriology", "Virology", "Parasitology", "Medical mycology", "Innate and adaptive immunity", "Antimicrobial resistance"),
    },
    {
        "slug": "pharmacology",
        "title": "Pharmacology",
        "category": "pharmaceutical-sciences",
        "icon": "capsule",
        "description": "Understand drug actions, disposition, interactions, and safe-use principles.",
        "topics": ("Pharmacokinetics", "Pharmacodynamics", "Drug interactions", "Antimicrobial drugs", "Adverse drug reactions", "Toxicology"),
    },
    {
        "slug": "internal-medicine",
        "title": "Internal Medicine",
        "category": "clinical-sciences",
        "icon": "stethoscope",
        "description": "Build a foundation across adult medical specialties and clinical reasoning.",
        "topics": ("Cardiology", "Pulmonology", "Gastroenterology", "Endocrinology", "Nephrology", "Infectious diseases"),
    },
    {
        "slug": "surgery",
        "title": "Surgery",
        "category": "clinical-sciences",
        "icon": "surgery",
        "description": "Explore surgical principles, perioperative care, and specialty practice.",
        "topics": ("General surgery", "Trauma and emergency surgery", "Orthopedics", "Neurosurgery", "Perioperative care"),
    },
    {
        "slug": "pediatrics",
        "title": "Pediatrics",
        "category": "clinical-sciences",
        "icon": "child",
        "description": "Learn about health, development, and disease from infancy through adolescence.",
        "topics": ("Growth and development", "Neonatal health", "Childhood infections", "Pediatric nutrition", "Adolescent health"),
    },
    {
        "slug": "obstetrics-gynecology",
        "title": "Obstetrics & Gynecology",
        "category": "clinical-sciences",
        "icon": "care",
        "description": "Study pregnancy, reproductive health, and gynecologic sciences.",
        "topics": ("Maternal physiology", "Antenatal care", "Labor and birth", "Reproductive health", "Gynecologic conditions"),
    },
    {
        "slug": "emergency-critical-care",
        "title": "Emergency & Critical Care",
        "category": "clinical-sciences",
        "icon": "pulse",
        "description": "Study emergency assessment, resuscitation principles, and critical-care science.",
        "topics": ("Initial assessment", "Airway and breathing principles", "Shock", "Trauma assessment", "Critical-care monitoring"),
    },
    {
        "slug": "neurology",
        "title": "Neurology",
        "category": "clinical-sciences",
        "icon": "anatomy",
        "description": "Explore nervous-system function, neurological disorders, and clinical examination.",
        "topics": ("Neurological examination", "Stroke", "Seizures", "Movement disorders", "Peripheral neuropathy"),
    },
    {
        "slug": "psychiatry",
        "title": "Psychiatry & Behavioral Health",
        "category": "clinical-sciences",
        "icon": "care",
        "description": "Learn behavioral health concepts, mental disorders, and evidence-informed care.",
        "topics": ("Mental-state examination", "Mood disorders", "Psychotic disorders", "Anxiety disorders", "Substance-use disorders"),
    },
    {
        "slug": "dermatology",
        "title": "Dermatology",
        "category": "clinical-sciences",
        "icon": "layers",
        "description": "Study skin structure, common patterns, and dermatologic conditions.",
        "topics": ("Skin morphology", "Inflammatory skin conditions", "Skin infections", "Pigmentary disorders", "Cutaneous tumors"),
    },
    {
        "slug": "ophthalmology-ent",
        "title": "Ophthalmology & ENT",
        "category": "clinical-sciences",
        "icon": "scan",
        "description": "Explore eye, ear, nose, and throat anatomy, examination, and conditions.",
        "topics": ("Eye examination", "Common eye conditions", "Hearing assessment", "Nose and sinus conditions", "Head and neck conditions"),
    },
    {
        "slug": "anesthesiology",
        "title": "Anesthesiology",
        "category": "clinical-sciences",
        "icon": "pulse",
        "description": "Learn the principles of anesthesia, pain science, and perioperative monitoring.",
        "topics": ("Anesthesia principles", "Airway assessment", "Perioperative monitoring", "Pain mechanisms", "Anesthetic pharmacology"),
    },
    {
        "slug": "family-geriatric-medicine",
        "title": "Family & Geriatric Medicine",
        "category": "clinical-sciences",
        "icon": "care",
        "description": "Study primary care, continuity, healthy aging, and palliative-care principles.",
        "topics": ("Primary-care principles", "Preventive care", "Multimorbidity", "Healthy aging", "Palliative-care principles"),
    },
    {
        "slug": "public-global-health",
        "title": "Public & Global Health",
        "category": "public-health",
        "icon": "globe",
        "description": "Understand population health, prevention, epidemiology, and health systems.",
        "topics": ("Epidemiology", "Biostatistics", "Health promotion", "Global health", "Disease surveillance", "Health systems"),
    },
    {
        "slug": "environmental-occupational-health",
        "title": "Environmental & Occupational Health",
        "category": "public-health",
        "icon": "globe",
        "description": "Understand environmental exposures, workplace health, and population risks.",
        "topics": ("Environmental health", "Occupational hazards", "Water and sanitation", "Climate and health", "Risk assessment"),
    },
    {
        "slug": "health-systems-research",
        "title": "Health Systems & Research",
        "category": "public-health",
        "icon": "layers",
        "description": "Explore health policy, research methods, evidence, and system design.",
        "topics": ("Health policy", "Health economics", "Research methodology", "Evidence-based healthcare", "Quality improvement"),
    },
    {
        "slug": "nursing-midwifery",
        "title": "Nursing & Midwifery",
        "category": "allied-health",
        "icon": "care",
        "description": "Explore nursing science, midwifery, and person-centered care education.",
        "topics": ("Nursing foundations", "Clinical assessment", "Maternal and newborn care", "Community nursing", "Patient safety"),
    },
    {
        "slug": "pharmacy",
        "title": "Pharmacy",
        "category": "allied-health",
        "icon": "capsule",
        "description": "Learn pharmaceutical sciences, medication safety, and rational medicine use.",
        "topics": ("Pharmaceutical sciences", "Medication safety", "Clinical pharmacy", "Pharmacotherapy principles", "Medicine information"),
    },
    {
        "slug": "laboratory-sciences",
        "title": "Medical Laboratory Sciences",
        "category": "allied-health",
        "icon": "lab",
        "description": "Study diagnostic laboratory methods, interpretation, and quality systems.",
        "topics": ("Hematology", "Clinical chemistry", "Medical microbiology", "Parasitology", "Molecular diagnostics", "Laboratory quality"),
    },
    {
        "slug": "diagnostic-imaging",
        "title": "Radiology & Diagnostic Imaging",
        "category": "allied-health",
        "icon": "scan",
        "description": "Learn imaging principles and structured interpretation for education.",
        "topics": ("X-ray fundamentals", "Chest radiography", "Ultrasound", "Computed tomography", "Magnetic resonance imaging", "ECG fundamentals"),
    },
    {
        "slug": "rehabilitation",
        "title": "Physiotherapy & Rehabilitation",
        "category": "allied-health",
        "icon": "movement",
        "description": "Explore movement, function, rehabilitation, and recovery sciences.",
        "topics": ("Movement science", "Musculoskeletal rehabilitation", "Neurological rehabilitation", "Exercise physiology", "Functional assessment"),
    },
    {
        "slug": "dentistry",
        "title": "Dentistry",
        "category": "allied-health",
        "icon": "tooth",
        "description": "Study oral health, dental sciences, and prevention.",
        "topics": ("Oral anatomy", "Oral pathology", "Preventive dentistry", "Dental materials", "Community oral health"),
    },
    {
        "slug": "biomedical-science",
        "title": "Biomedical Science",
        "category": "allied-health",
        "icon": "molecule",
        "description": "Connect laboratory science, human biology, and translational health research.",
        "topics": ("Molecular diagnostics", "Cellular biology", "Translational research", "Biomedical laboratory methods", "Research ethics"),
    },
)


def seed_curriculum(session: Session) -> None:
    existing = set(session.scalars(select(Subject.slug)))
    for subject_data in CURRICULUM:
        if subject_data["slug"] in existing:
            continue
        subject = Subject(
            slug=str(subject_data["slug"]),
            title=str(subject_data["title"]),
            category=str(subject_data["category"]),
            icon=str(subject_data["icon"]),
            description=str(subject_data["description"]),
        )
        subject.topics = [
            Topic(
                slug=f'{subject_data["slug"]}-{topic.lower().replace(" & ", "-").replace(" ", "-")}',
                title=topic,
            )
            for topic in subject_data["topics"]
        ]
        session.add(subject)
    session.commit()
