import { api } from "./api";

export type AssistantAnswer = {
  conversation_id: string;
  message_id: string;
  answer: string;
  safety_label: string;
  intent: string;
  confidence: number;
  citations: Array<{ title: string; url: string; revision: string }>;
  products: Array<{
    id: string;
    slug: string;
    name: string;
    brand: string;
    category: string;
    description: string;
    available: boolean;
    offer_count: number;
    available_quantity: number;
    url: string;
    price: null | {
      final_minor: number;
      list_minor: number;
      currency: string;
    };
    seller: null | { display_name: string };
  }>;
  follow_up_questions: string[];
  requires_human: boolean;
  latency_ms: number;
  policy_version: string;
  consultation: null | {
    kind: "skin" | "hair";
    stage: string;
    progress: number;
    summary: string;
    known: {
      skin_type?: string | null;
      concerns?: string[];
      sensitive?: boolean | null;
      budget?: string | null;
      hair_issue?: string | null;
      scalp_type?: string | null;
    };
    missing: string[];
  };
};

export type SourcingRequest = {
  id: string;
  public_number: string;
  name: string;
  brand_name: string;
  status: string;
  vote_count: number;
  transitions: Array<{
    to_state: string;
    public_note: string;
    occurred_at: string;
  }>;
};

export type SupportTicket = {
  id: string;
  public_number: string;
  subject: string;
  category: string;
  severity: string;
  status: string;
  first_response_due_at: string;
  resolution_due_at: string;
};

export function assistant(
  question: string,
  session: string,
  conversationId?: string,
) {
  return api<AssistantAnswer>("/operations/assistant/ask/", {
    method: "POST",
    headers: { "X-Assistant-Session": session },
    body: JSON.stringify({
      question,
      conversation_id: conversationId,
      locale: "fa",
      memory_consent: false,
    }),
  });
}

export function createSourcing(payload: Record<string, unknown>) {
  return api<SourcingRequest>("/operations/sourcing/", {
    method: "POST",
    body: JSON.stringify(payload),
  });
}

export function createTicket(payload: Record<string, unknown>) {
  return api<SupportTicket>("/operations/support/tickets/", {
    method: "POST",
    body: JSON.stringify(payload),
  });
}
