-- Enable pgvector extension
CREATE EXTENSION IF NOT EXISTS vector;

-- Category Enum
CREATE TYPE need_category AS ENUM (
    'Calories', 
    'Connection', 
    'Financial', 
    'Medical', 
    'Education', 
    'Housing', 
    'Other'
);

-- Safety Status Enum
CREATE TYPE safety_status AS ENUM (
    'Safe', 
    'Flagged', 
    'Rejected'
);

-- Vibe Tier Enum
CREATE TYPE vibe_tier AS ENUM (
    'Direct Need', 
    'Aspirational Wish', 
    'Systemic Gap'
);

-- Source Enum
CREATE TYPE need_source AS ENUM (
    'Direct', 
    'Inferred'
);

-- Needs Table
CREATE TABLE needs (
    intent_id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
    raw_text TEXT NOT NULL,
    category need_category NOT NULL,
    safety_status safety_status NOT NULL,
    vibe_tier vibe_tier NOT NULL,
    urgency_score INTEGER CHECK (urgency_score >= 1 AND urgency_score <= 10),
    source need_source NOT NULL,
    vector_embedding vector(768), -- Assumes standard 768-dimensional embeddings
    claimed_by UUID[],
    created_at TIMESTAMP WITH TIME ZONE DEFAULT CURRENT_TIMESTAMP
);
