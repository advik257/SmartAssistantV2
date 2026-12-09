
create extension if not exists vector;

create table if not exists users (
  id bigserial primary key,
  username text unique not null,
  password_hash text not null,
  city text not null,
  pan_masked text not null,
  pan_hash text unique not null,
  created_at timestamptz default now()
);

create table if not exists cities (
  id bigserial primary key,
  city text unique not null,
  description text not null,
  embedding vector(1024)
);

create table if not exists chat_history (
  id bigserial primary key,
  username text not null,
  question text not null,
  answer text not null,
  agent_used text not null,
  created_at timestamptz default now()
);