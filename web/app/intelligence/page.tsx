import "@blueprintjs/core/lib/css/blueprint.css";
import "./graph.css";
import data from "../../../intelligence/src/company-data.json";
import Intelligence from "../../components/Intelligence";
import type {Dataset} from "../../components/types";
export default function Page(){return <Intelligence data={data as unknown as Dataset}/>}
