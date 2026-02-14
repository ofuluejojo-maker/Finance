// TrueNorth Auto Finance – Next.js (App Router)
// Placeholder brand name: replace "TrueNorth Auto Finance" anywhere when ready

// =============================
// app/layout.tsx
// =============================
import './globals.css'

export const metadata = {
  title: 'TrueNorth Auto Finance | Get Approved Anywhere in Canada',
  description: 'Prime and subprime auto financing. Canada-wide pre-approvals.'
}

export default function RootLayout({ children }: { children: React.ReactNode }) {
  return (
    <html lang="en">
      <body>{children}</body>
    </html>
  )
}

// =============================
// app/page.tsx (Homepage)
// =============================
'use client'

export default function Home() {
  return (
    <main className="min-h-screen bg-gray-50 text-gray-900">
      <section className="max-w-6xl mx-auto px-6 py-20">
        <h1 className="text-4xl md:text-5xl font-bold mb-4">
          Get Approved for a Car — Anywhere in Canada
        </h1>
        <p className="text-lg mb-6">
          Prime • Bad Credit • Newcomers • Self-Employed
        </p>
        <a href="/apply" className="inline-block bg-black text-white px-6 py-3 rounded-xl">
          Get Pre-Approved Now
        </a>
      </section>

      <section className="bg-white py-16">
        <div className="max-w-6xl mx-auto grid md:grid-cols-3 gap-8 px-6">
          <div>
            <h3 className="font-semibold text-xl">Apply Online</h3>
            <p>Quick, secure pre-approval form.</p>
          </div>
          <div>
            <h3 className="font-semibold text-xl">Get Matched</h3>
            <p>Options that fit your credit situation.</p>
          </div>
          <div>
            <h3 className="font-semibold text-xl">Drive Forward</h3>
            <p>Choose a vehicle and get on the road fast.</p>
          </div>
        </div>
      </section>
    </main>
  )
}

// =============================
// app/apply/page.tsx (Pre-Approval Form)
// =============================
'use client'
import { useState } from 'react'

export default function Apply() {
  const [form, setForm] = useState({})

  const handleSubmit = async (e: any) => {
    e.preventDefault()
    await fetch('/api/lead', {
      method: 'POST',
      headers: { 'Content-Type': 'application/json' },
      body: JSON.stringify(form)
    })
    window.location.href = '/thank-you'
  }

  return (
    <main className="min-h-screen bg-gray-50 px-6 py-16">
      <h2 className="text-3xl font-bold mb-6">Car Loan Pre-Approval</h2>
      <form onSubmit={handleSubmit} className="max-w-xl space-y-4">
        <input placeholder="Full Name" className="w-full p-3 rounded" onChange={e => setForm({ ...form, name: e.target.value })} />
        <input placeholder="Phone" className="w-full p-3 rounded" />
        <input placeholder="Email" className="w-full p-3 rounded" />
        <input placeholder="City / Province" className="w-full p-3 rounded" />
        <select className="w-full p-3 rounded">
          <option>Credit Range</option>
          <option>Excellent</option>
          <option>Good</option>
          <option>Fair</option>
          <option>Poor</option>
        </select>
        <button className="bg-black text-white px-6 py-3 rounded-xl">Submit</button>
      </form>
    </main>
  )
}

// =============================
// app/thank-you/page.tsx
// =============================
export default function ThankYou() {
  return (
    <main className="min-h-screen flex items-center justify-center bg-white">
      <div className="text-center max-w-md">
        <h2 className="text-3xl font-bold mb-4">You’re One Step Closer to Approval</h2>
        <p>A local auto finance specialist will contact you shortly.</p>
      </div>
    </main>
  )
}

// =============================
// app/api/lead/route.ts (Lead Capture + Email Delivery)
import { NextResponse } from 'next/server'

export async function POST(req: Request) {
  const data = await req.json()

  // === EMAIL DELIVERY ===
  // Uses Resend (recommended) or any SMTP service
  // Env vars required:
  // RESEND_API_KEY=your_key_here
  // LEAD_RECEIVER_EMAIL=ofuluejojo@gmail.com

  try {
    const res = await fetch('https://api.resend.com/emails', {
      method: 'POST',
      headers: {
        'Authorization': `Bearer ${process.env.RESEND_API_KEY}`,
        'Content-Type': 'application/json'
      },
      body: JSON.stringify({
        from: 'TrueNorth Auto Finance <leads@truenorthautofinance.com>',
        to: [process.env.LEAD_RECEIVER_EMAIL || 'ofuluejojo@gmail.com'],
        subject: '🚗 New Auto Finance Lead – TrueNorth Auto Finance',
        html: `
          <h2>New Lead Received</h2>
          <pre>${JSON.stringify(data, null, 2)}</pre>
        `
      })
    })

    if (!res.ok) {
      console.error('Email send failed')
    }
  } catch (err) {
    console.error('Email error:', err)
  }

  return NextResponse.json({ success: true })
}({ success: true })
}

// =============================
// app/globals.css
// =============================
@tailwind base;
@tailwind components;
@tailwind utilities;
