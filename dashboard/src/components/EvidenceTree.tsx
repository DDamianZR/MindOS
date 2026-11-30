import { relationLabel } from "@/lib/object-type-style";
import type { ExplainEvidenceDto } from "@/lib/types";

import { Badge } from "./ui";
import { ObjectTypeBadge } from "./ObjectTypeBadge";

export function EvidenceTree({ evidence, depth }: { evidence: ExplainEvidenceDto; depth: number }) {
  return (
    <li className="border-l border-hairline pl-5">
      <div className="py-4">
        <div className="flex flex-wrap items-center gap-2">
          <ObjectTypeBadge objectType={evidence.object_type} />
          <span className="min-w-0 break-words text-body-sm font-medium text-obsidian">{evidence.title}</span>
          <Badge>{relationLabel(evidence.relation_type)}</Badge>
        </div>
        {evidence.content && (
          <p className="mt-2 line-clamp-2 break-words text-body-sm text-slate">{evidence.content}</p>
        )}
        <p className="mt-2 text-caption text-muted tabular-nums">
          confianza {evidence.confidence.toFixed(2)} · importancia {evidence.importance.toFixed(2)}
          {evidence.source && ` · origen ${evidence.source.kind}`}
        </p>
      </div>
      {evidence.supporting.length > 0 && depth < 6 && (
        <ul>
          {evidence.supporting.map((child, i) => (
            <EvidenceTree key={`${child.node_id}-${i}`} evidence={child} depth={depth + 1} />
          ))}
        </ul>
      )}
    </li>
  );
}
