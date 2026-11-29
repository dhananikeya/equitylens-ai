import data from "../../../intelligence/src/company-data.json";
import IndustryComparison from "../../components/IndustryComparison";
import type {Dataset} from "../../components/types";
export default function Page(){return <IndustryComparison data={data as unknown as Dataset}/>}
