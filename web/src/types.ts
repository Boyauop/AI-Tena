export type Topic = {
  id: number;
  slug: string;
  title: string;
  description: string;
};

export type Subject = {
  id: number;
  slug: string;
  title: string;
  category: string;
  description: string;
  icon: string;
  topics: Topic[];
};

export type Curriculum = {
  subjects: Subject[];
  total_subjects: number;
  total_topics: number;
  total_domains: number;
};
