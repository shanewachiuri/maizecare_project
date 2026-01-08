-- Phase One: Database Schema for MaizeCare (PostgreSQL)

-- 1. Users Table (RBAC Foundation)
CREATE TABLE "user" (
    id SERIAL PRIMARY KEY,
    username VARCHAR(150) UNIQUE NOT NULL,
    password_hash TEXT NOT NULL,
    email VARCHAR(254) UNIQUE NOT NULL,
    full_name VARCHAR(255),
    role VARCHAR(50) NOT NULL CHECK (
        role IN (
            'Farmer',
            'Agricultural_Officer',
            'Admin'
        )
    ),
    is_active BOOLEAN NOT NULL DEFAULT TRUE,
    created_at TIMESTAMP
    WITH
        TIME ZONE DEFAULT CURRENT_TIMESTAMP,
        last_login TIMESTAMP
    WITH
        TIME ZONE
);

-- 2. Disease Report Table (Core Data Model)
-- Stores the geotagged disease reports uploaded by farmers.
CREATE TABLE disease_report (
    id SERIAL PRIMARY KEY,
    farmer_id INTEGER REFERENCES "user"(id) ON DELETE CASCADE,
    latitude DECIMAL(10, 8) NOT NULL, -- Sub-meter GPS accuracy mandate
    longitude DECIMAL(11, 8) NOT NULL,
    image_path VARCHAR(255) NOT NULL, -- Path to stored image
    upload_time TIMESTAMP WITH TIME ZONE DEFAULT CURRENT_TIMESTAMP,

-- AI Diagnosis Results
ai_prediction VARCHAR(100), confidence DECIMAL(5, 4),

-- Officer Validation (Optional for Phase 1, but necessary for RBAC utility)
validation_status VARCHAR(50) DEFAULT 'Pending' CHECK (
    validation_status IN (
        'Pending',
        'Confirmed',
        'Rejected'
    )
),
validated_by_id INTEGER REFERENCES "user" (id) ON DELETE SET NULL,

-- Geospatial index for faster heatmap generation/querying
geom GEOMETRY(Point, 4326) GENERATED ALWAYS AS (ST_SetSRID(ST_MakePoint(longitude, latitude), 4326)) STORED
);

-- 3. Alert Log Table (For Officer Alerts)
CREATE TABLE alert_log (
    id SERIAL PRIMARY KEY,
    officer_id INTEGER REFERENCES "user" (id) ON DELETE CASCADE,
    report_id INTEGER REFERENCES disease_report (id) ON DELETE CASCADE,
    alert_time TIMESTAMP
    WITH
        TIME ZONE DEFAULT CURRENT_TIMESTAMP,
        message TEXT NOT NULL,
        is_read BOOLEAN DEFAULT FALSE
);

-- 4. Treatment Recommendations (Static/Curated Data for Actionable Insights)
CREATE TABLE treatment_recommendation (
    id SERIAL PRIMARY KEY,
    disease_name VARCHAR(100) UNIQUE NOT NULL,
    recommendation_swahili TEXT NOT NULL,
    recommendation_english TEXT NOT NULL
);

-- Seed data for basic recommendations
INSERT INTO
    treatment_recommendation (
        disease_name,
        recommendation_swahili,
        recommendation_english
    )
VALUES (
        'Maize Blight',
        'Tumia dawa ya kuvu inayoitwa Mancozeb au Azoxystrobin, na ondoa mimea iliyoathirika.',
        'Apply a fungicide like Mancozeb or Azoxystrobin, and remove severely infected plants.'
    ),
    (
        'Gray Leaf Spot (GLS)',
        'Badilisha mbegu zinazostahimili na upunguze unyevu kwenye shamba.',
        'Use resistant maize varieties and reduce field humidity.'
    ),
    (
        'Healthy',
        'Endelea na utunzaji mzuri wa mazao.',
        'Continue with good crop management practices.'
    );