export type Review = {
    id: string;
    requirement_id: string;
    status: "PASS" | "FAIL";
};