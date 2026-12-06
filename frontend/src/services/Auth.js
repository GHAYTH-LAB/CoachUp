// frontend/src/Auth.js
// Supabase authentication helpers: email/password, OAuth, logout, session.
import { supabase } from './supabase' // adjust if your client lives elsewhere, e.g. './lib/supabase'

// Every helper returns { data, error } like the Supabase client does.
// It never throws, so callers only need to check `error`.
async function run(promise) {
  try {
    const { data, error } = await promise
    return { data: data ?? null, error: error ?? null }
  } catch (error) {
    return { data: null, error }
  }
}

// Browser-only (not usable with SSR). Must be listed under
// Authentication > URL Configuration > Redirect URLs in the Supabase dashboard.
const defaultRedirect = () => window.location.origin

/* ---------- Email / password ---------- */

// Extra settings go in `options`, e.g. { data: { name: 'Sam' } } for user metadata.
// With email confirmation enabled, data.session is null until the user confirms,
// and an already-registered email returns no error, so show "check your email"
// instead of assuming the account was created.
export function signUp(email, password, options = {}) {
  return run(
    supabase.auth.signUp({
      email,
      password,
      options: { emailRedirectTo: defaultRedirect(), ...options },
    })
  )
}

export function signIn(email, password) {
  return run(supabase.auth.signInWithPassword({ email, password }))
}

/* ---------- OAuth ---------- */

// provider: 'google' | 'github' | 'discord' | ... (must be enabled in the Supabase dashboard)
// The browser is redirected to the provider and back to `redirectTo`.
export function signInWithOAuth(provider = 'google', redirectTo = defaultRedirect()) {
  return run(
    supabase.auth.signInWithOAuth({
      provider,
      options: { redirectTo },
    })
  )
}

/* ---------- Logout ---------- */

export function signOut() {
  return run(supabase.auth.signOut())
}

/* ---------- Session / user ---------- */

// Reads the session from local storage without verifying the token: fine for UI state.
export async function getSession() {
  const { data, error } = await run(supabase.auth.getSession())
  return { session: data?.session ?? null, error }
}

// Verifies the token with the Supabase server: use this for security-sensitive checks.
export async function getUser() {
  const { data, error } = await run(supabase.auth.getUser())
  return { user: data?.user ?? null, error }
}

// Subscribe to login / logout / token refresh events.
// Returns an unsubscribe function (call it in a React useEffect cleanup).
// Don't `await` other Supabase calls inside the callback (it can deadlock):
// set state there and fetch data elsewhere.
export function onAuthChange(callback) {
  const { data } = supabase.auth.onAuthStateChange((event, session) => {
    callback(event, session)
  })
  return () => data.subscription.unsubscribe()
}

/* ---------- Single entry point (kept for existing callers) ---------- */

export function auth(type, { email, password, provider = 'google', redirectTo, options } = {}) {
  switch (type) {
    case 'signup':
      return signUp(email, password, options)
    case 'login':
      return signIn(email, password)
    case 'oauth':
      return signInWithOAuth(provider, redirectTo)
    case 'logout':
      return signOut()
    default:
      return Promise.resolve({ data: null, error: new Error(`Unknown auth type: ${type}`) })
  }
}
