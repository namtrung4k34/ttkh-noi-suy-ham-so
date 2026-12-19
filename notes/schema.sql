-- One Supabase project per study group. Membership is managed in the SQL editor.
begin;
create table public.study_members (
  id uuid primary key references auth.users on delete cascade,
  name text not null check (length(trim(name)) between 1 and 80)
);
create table public.study_notes (
  id uuid primary key default gen_random_uuid(),
  author uuid not null default auth.uid() references auth.users on delete cascade,
  anchor jsonb not null check (jsonb_typeof(anchor) = 'object' and length(anchor::text) <= 16000),
  body text not null check (length(body) <= 8000),
  kind text not null check (kind in ('important','question','oral','memo')),
  shared boolean not null default false,
  done boolean not null default false,
  created timestamptz not null default now(),
  version integer not null default 1
);
create table public.study_replies (
  id uuid primary key default gen_random_uuid(),
  author uuid not null default auth.uid() references auth.users on delete cascade,
  note_id uuid not null references public.study_notes on delete cascade,
  body text not null check (length(trim(body)) between 1 and 8000),
  created timestamptz not null default now()
);
create index on public.study_replies(note_id);
alter table public.study_members enable row level security;
alter table public.study_notes enable row level security;
alter table public.study_replies enable row level security;
revoke all on public.study_members, public.study_notes, public.study_replies from public, anon, authenticated;
grant select on public.study_members, public.study_notes, public.study_replies to authenticated;
grant insert(anchor,body,kind,shared), update(body,kind,done,version), delete on public.study_notes to authenticated;
grant insert(note_id,body), delete on public.study_replies to authenticated;

create function public.study_member() returns boolean language sql stable security definer
set search_path = '' as $$
  select exists (select 1 from public.study_members where id = auth.uid());
$$;
revoke all on function public.study_member() from public, anon;
grant execute on function public.study_member() to authenticated;
create policy roster on public.study_members for select to authenticated using (public.study_member());
create policy visible on public.study_notes for select to authenticated
 using (public.study_member() and (shared or author = auth.uid()));
create policy add_note on public.study_notes for insert to authenticated
 with check (public.study_member() and author = auth.uid());
create policy edit_own on public.study_notes for update to authenticated
 using (public.study_member() and author = auth.uid())
 with check (public.study_member() and author = auth.uid());
create policy remove_own on public.study_notes for delete to authenticated
 using (public.study_member() and author = auth.uid());
create policy read_thread on public.study_replies for select to authenticated
 using (exists(select from public.study_notes n where n.id = note_id and n.shared));
create policy reply on public.study_replies for insert to authenticated
 with check (author = auth.uid() and exists(select from public.study_notes n where n.id = note_id and n.shared));
create policy remove_reply on public.study_replies for delete to authenticated
 using (public.study_member() and author = auth.uid());
commit;
