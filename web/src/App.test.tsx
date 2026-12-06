import { afterEach, describe, expect, it, vi } from "vitest";
import { cleanup, render, screen, waitFor } from "@testing-library/react";
import userEvent from "@testing-library/user-event";

import App from "./App";

afterEach(() => {
  cleanup();
  vi.restoreAllMocks();
});

const curriculum = {
  total_subjects: 2,
  total_topics: 3,
  total_domains: 2,
  subjects: [
    {
      id: 1,
      slug: "anatomy",
      title: "Anatomy",
      category: "basic-sciences",
      description: "Study body structure.",
      icon: "anatomy",
      topics: [{ id: 1, slug: "neuroanatomy", title: "Neuroanatomy", description: "" }],
    },
    {
      id: 2,
      slug: "public-health",
      title: "Public & Global Health",
      category: "public-health",
      description: "Learn population health.",
      icon: "globe",
      topics: [{ id: 2, slug: "epidemiology", title: "Epidemiology", description: "" }],
    },
  ],
};

describe("AI Tena curriculum browser", () => {
  it("loads subjects from the curriculum API", async () => {
    vi.stubGlobal("fetch", vi.fn().mockResolvedValue(new Response(JSON.stringify(curriculum))));
    render(<App />);

    expect(await screen.findByRole("heading", { name: "Anatomy" })).toBeInTheDocument();
    expect(screen.getByText("Neuroanatomy")).toBeInTheDocument();
  });

  it("requests a selected category", async () => {
    const fetchMock = vi.fn().mockResolvedValue(new Response(JSON.stringify(curriculum)));
    vi.stubGlobal("fetch", fetchMock);
    render(<App />);

    await screen.findByRole("heading", { name: "Anatomy" });
    await userEvent.click(screen.getByRole("button", { name: "Public health" }));

    await waitFor(() => {
      expect(fetchMock).toHaveBeenLastCalledWith(
        "/api/v1/curriculum?category=public-health",
        expect.objectContaining({ signal: expect.any(AbortSignal) }),
      );
    });
  });

  it("shows a clear error state when the API fails", async () => {
    vi.stubGlobal("fetch", vi.fn().mockResolvedValue(new Response("{}", { status: 503 })));
    render(<App />);

    expect(await screen.findByRole("alert")).toHaveTextContent("We couldn’t load the learning library.");
  });

  it("expands a subject and selects a topic without claiming to generate content", async () => {
    vi.stubGlobal("fetch", vi.fn().mockResolvedValue(new Response(JSON.stringify(curriculum))));
    render(<App />);

    await screen.findByRole("heading", { name: "Anatomy" });
    await userEvent.click(screen.getByRole("button", { name: "Explore Anatomy topics" }));
    await userEvent.click(screen.getByRole("button", { name: "Neuroanatomy" }));

    expect(screen.getByRole("heading", { name: "Neuroanatomy" })).toBeInTheDocument();
    expect(screen.getByText(/Source-grounded notes, quizzes, and tutoring are planned/)).toBeInTheDocument();
  });
});
