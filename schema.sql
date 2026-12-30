-- ============================================
-- KPI Dashboard — Supabase PostgreSQL Schema
-- Jalankan SQL ini di Supabase SQL Editor
-- ============================================

-- Buat tabel utama
CREATE TABLE IF NOT EXISTS kpi_projects (
  id                          BIGSERIAL PRIMARY KEY,
  title                       TEXT,
  customer                    TEXT,
  product_description         TEXT,
  ordered_qty                 INTEGER DEFAULT 0,
  delivered_qty               INTEGER DEFAULT 0,
  assigned_to                 TEXT,
  sales                       TEXT,
  design                      TEXT,
  tags                        TEXT,
  stage                       TEXT,
  order_date                  TIMESTAMPTZ,
  deadline                    TIMESTAMPTZ,
  file_in                     TIMESTAMPTZ,
  progress_aw                 TIMESTAMPTZ,
  send_aw_ke_cust             TIMESTAMPTZ,
  acc_aw_dari_cust            TIMESTAMPTZ,
  send_ke_digital_print       TIMESTAMPTZ,
  receive_digital             TIMESTAMPTZ,
  send_digital_ke_cust        TIMESTAMPTZ,
  acc_digital_dari_cust       TIMESTAMPTZ,
  progress_dummy              TIMESTAMPTZ,
  send_dummy                  TIMESTAMPTZ,
  acc_dummy_dari_cust         TIMESTAMPTZ,
  progress_layout             TIMESTAMPTZ,
  lempar_file_ke_ctp          TIMESTAMPTZ,
  progress_layout_ctp         TIMESTAMPTZ,
  done_layout_ctp             TIMESTAMPTZ,
  review                      TIMESTAMPTZ,
  keluar_plat                 TIMESTAMPTZ,
  progress_revisi_aw          TIMESTAMPTZ,
  progress_revisi_dummy       TIMESTAMPTZ,
  desain_dari_prima           TIMESTAMPTZ,
  desain_prima_selesai        TIMESTAMPTZ,
  manufacture_baru            BOOLEAN DEFAULT FALSE,
  manufacture_repeat          BOOLEAN DEFAULT FALSE,
  manufacture_repeat_perubahan BOOLEAN DEFAULT FALSE,
  created_at                  TIMESTAMPTZ DEFAULT NOW(),
  updated_at                  TIMESTAMPTZ DEFAULT NOW()
);

-- Index untuk performa query
CREATE INDEX IF NOT EXISTS idx_kpi_design ON kpi_projects(design);
CREATE INDEX IF NOT EXISTS idx_kpi_order_date ON kpi_projects(order_date);
CREATE INDEX IF NOT EXISTS idx_kpi_stage ON kpi_projects(stage);
CREATE INDEX IF NOT EXISTS idx_kpi_title ON kpi_projects(title);

-- Enable Row Level Security (RLS)
ALTER TABLE kpi_projects ENABLE ROW LEVEL SECURITY;

-- RLS Policy: internal tool — full akses untuk semua user (idempotent)
DO $$
BEGIN
  IF NOT EXISTS (SELECT 1 FROM pg_policies WHERE tablename = 'kpi_projects' AND policyname = 'Allow public read') THEN
    CREATE POLICY "Allow public read"   ON kpi_projects FOR SELECT USING (true);
  END IF;
  IF NOT EXISTS (SELECT 1 FROM pg_policies WHERE tablename = 'kpi_projects' AND policyname = 'Allow public insert') THEN
    CREATE POLICY "Allow public insert" ON kpi_projects FOR INSERT WITH CHECK (true);
  END IF;
  IF NOT EXISTS (SELECT 1 FROM pg_policies WHERE tablename = 'kpi_projects' AND policyname = 'Allow public update') THEN
    CREATE POLICY "Allow public update" ON kpi_projects FOR UPDATE USING (true);
  END IF;
  IF NOT EXISTS (SELECT 1 FROM pg_policies WHERE tablename = 'kpi_projects' AND policyname = 'Allow public delete') THEN
    CREATE POLICY "Allow public delete" ON kpi_projects FOR DELETE USING (true);
  END IF;
END $$;

-- Trigger untuk auto-update updated_at
CREATE OR REPLACE FUNCTION update_updated_at()
RETURNS TRIGGER AS $$
BEGIN
  NEW.updated_at = NOW();
  RETURN NEW;
END;
$$ LANGUAGE plpgsql;

DROP TRIGGER IF EXISTS trigger_update_timestamp ON kpi_projects;
CREATE TRIGGER trigger_update_timestamp
  BEFORE UPDATE ON kpi_projects
  FOR EACH ROW
  EXECUTE FUNCTION update_updated_at();

-- Migrasi aman untuk database existing (Kategori Baru 2027: Desain dari Prima)
ALTER TABLE kpi_projects ADD COLUMN IF NOT EXISTS desain_dari_prima TIMESTAMPTZ;
ALTER TABLE kpi_projects ADD COLUMN IF NOT EXISTS desain_prima_selesai TIMESTAMPTZ;

-- Tabel Pengaturan CMS KPI Terpusat (Disinkronkan ke semua perangkat)
CREATE TABLE IF NOT EXISTS kpi_settings (
  key         TEXT PRIMARY KEY,
  value       JSONB NOT NULL,
  updated_by  TEXT DEFAULT 'admin',
  updated_at  TIMESTAMPTZ DEFAULT NOW()
);

ALTER TABLE kpi_settings ENABLE ROW LEVEL SECURITY;

DO $$
BEGIN
  IF NOT EXISTS (SELECT 1 FROM pg_policies WHERE tablename = 'kpi_settings' AND policyname = 'Allow public read settings') THEN
    CREATE POLICY "Allow public read settings" ON kpi_settings FOR SELECT USING (true);
  END IF;
  IF NOT EXISTS (SELECT 1 FROM pg_policies WHERE tablename = 'kpi_settings' AND policyname = 'Allow public insert settings') THEN
    CREATE POLICY "Allow public insert settings" ON kpi_settings FOR INSERT WITH CHECK (true);
  END IF;
  IF NOT EXISTS (SELECT 1 FROM pg_policies WHERE tablename = 'kpi_settings' AND policyname = 'Allow public update settings') THEN
    CREATE POLICY "Allow public update settings" ON kpi_settings FOR UPDATE USING (true);
  END IF;
END $$;

DROP TRIGGER IF EXISTS trigger_update_settings_timestamp ON kpi_settings;
CREATE TRIGGER trigger_update_settings_timestamp
  BEFORE UPDATE ON kpi_settings
  FOR EACH ROW
  EXECUTE FUNCTION update_updated_at();
