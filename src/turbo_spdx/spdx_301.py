#
# Copyright (c) nexB Inc. and others. All rights reserved.
# SPDX-License-Identifier: Apache-2.0
# See http://www.apache.org/licenses/LICENSE-2.0 for the license text.
# See https://github.com/aboutcode-org/turbo-spdx for support or download.
# See https://aboutcode.org for more information about nexB OSS projects.
#

from __future__ import annotations

from enum import Enum
from enum import StrEnum
from re import compile
from typing import Annotated
from typing import Literal

from pydantic import BaseModel
from pydantic import ConfigDict
from pydantic import Field
from pydantic import RootModel
from pydantic import conint
from pydantic import constr
from typing_extensions import TypeAliasType


class Type(StrEnum):
    ai_EnergyConsumption = "ai_EnergyConsumption"


class Type1(StrEnum):
    ai_EnergyConsumptionDescription = "ai_EnergyConsumptionDescription"


class PropAiEnergyConsumptionDescriptionAiEnergyUnit(Enum):
    kilowattHour = "kilowattHour"
    megajoule = "megajoule"
    other = "other"


class Type2(StrEnum):
    ai_EnergyUnitType = "ai_EnergyUnitType"


class Type3(StrEnum):
    ai_SafetyRiskAssessmentType = "ai_SafetyRiskAssessmentType"


class Type4(StrEnum):
    AnnotationType = "AnnotationType"


class Type5(StrEnum):
    CreationInfo = "CreationInfo"


class PropCreationInfoCreated(RootModel[str]):
    model_config = ConfigDict(
        regex_engine="python-re",
    )
    root: constr(
        pattern=r"(?=^[0-9]{4}-[0-1][0-9]-[0-3][0-9]T[0-2][0-9]:[0-6][0-9]:[0-6][0-9](Z|[+-][0-9]{2}:[0-9]{2})$)(?=^\d\d\d\d-\d\d-\d\dT\d\d:\d\d:\d\dZ$)"
    )


class Type6(StrEnum):
    DictionaryEntry = "DictionaryEntry"


class PropElementCollectionProfileConformance(Enum):
    ai = "ai"
    build = "build"
    core = "core"
    dataset = "dataset"
    expandedLicensing = "expandedLicensing"
    extension = "extension"
    lite = "lite"
    security = "security"
    simpleLicensing = "simpleLicensing"
    software = "software"


class Type7(StrEnum):
    ExternalIdentifier = "ExternalIdentifier"


class PropExternalIdentifierExternalIdentifierType(Enum):
    cpe22 = "cpe22"
    cpe23 = "cpe23"
    cve = "cve"
    email = "email"
    gitoid = "gitoid"
    other = "other"
    packageUrl = "packageUrl"
    securityOther = "securityOther"
    swhid = "swhid"
    swid = "swid"
    urlScheme = "urlScheme"


class Type8(StrEnum):
    ExternalIdentifierType = "ExternalIdentifierType"


class Type9(StrEnum):
    ExternalMap = "ExternalMap"


class Type10(StrEnum):
    ExternalRef = "ExternalRef"


class PropExternalRefExternalRefType(Enum):
    altDownloadLocation = "altDownloadLocation"
    altWebPage = "altWebPage"
    binaryArtifact = "binaryArtifact"
    bower = "bower"
    buildMeta = "buildMeta"
    buildSystem = "buildSystem"
    certificationReport = "certificationReport"
    chat = "chat"
    componentAnalysisReport = "componentAnalysisReport"
    cwe = "cwe"
    documentation = "documentation"
    dynamicAnalysisReport = "dynamicAnalysisReport"
    eolNotice = "eolNotice"
    exportControlAssessment = "exportControlAssessment"
    funding = "funding"
    issueTracker = "issueTracker"
    license = "license"
    mailingList = "mailingList"
    mavenCentral = "mavenCentral"
    metrics = "metrics"
    npm = "npm"
    nuget = "nuget"
    other = "other"
    privacyAssessment = "privacyAssessment"
    productMetadata = "productMetadata"
    purchaseOrder = "purchaseOrder"
    qualityAssessmentReport = "qualityAssessmentReport"
    releaseHistory = "releaseHistory"
    releaseNotes = "releaseNotes"
    riskAssessment = "riskAssessment"
    runtimeAnalysisReport = "runtimeAnalysisReport"
    secureSoftwareAttestation = "secureSoftwareAttestation"
    securityAdversaryModel = "securityAdversaryModel"
    securityAdvisory = "securityAdvisory"
    securityFix = "securityFix"
    securityOther = "securityOther"
    securityPenTestReport = "securityPenTestReport"
    securityPolicy = "securityPolicy"
    securityThreatModel = "securityThreatModel"
    socialMedia = "socialMedia"
    sourceArtifact = "sourceArtifact"
    staticAnalysisReport = "staticAnalysisReport"
    support = "support"
    vcs = "vcs"
    vulnerabilityDisclosureReport = "vulnerabilityDisclosureReport"
    vulnerabilityExploitabilityAssessment = "vulnerabilityExploitabilityAssessment"


class Type11(StrEnum):
    ExternalRefType = "ExternalRefType"


class Type12(StrEnum):
    HashAlgorithm = "HashAlgorithm"


class Type13(StrEnum):
    IndividualElement = "IndividualElement"


class Type14(StrEnum):
    LifecycleScopeType = "LifecycleScopeType"


class Type15(StrEnum):
    NamespaceMap = "NamespaceMap"


class Type16(StrEnum):
    PackageVerificationCode = "PackageVerificationCode"


class PropPackageVerificationCodeAlgorithm(Enum):
    adler32 = "adler32"
    blake2b256 = "blake2b256"
    blake2b384 = "blake2b384"
    blake2b512 = "blake2b512"
    blake3 = "blake3"
    crystalsDilithium = "crystalsDilithium"
    crystalsKyber = "crystalsKyber"
    falcon = "falcon"
    md2 = "md2"
    md4 = "md4"
    md5 = "md5"
    md6 = "md6"
    other = "other"
    sha1 = "sha1"
    sha224 = "sha224"
    sha256 = "sha256"
    sha384 = "sha384"
    sha3_224 = "sha3_224"
    sha3_256 = "sha3_256"
    sha3_384 = "sha3_384"
    sha3_512 = "sha3_512"
    sha512 = "sha512"


class Type17(StrEnum):
    PositiveIntegerRange = "PositiveIntegerRange"


class Type18(StrEnum):
    PresenceType = "PresenceType"


class Type19(StrEnum):
    ProfileIdentifierType = "ProfileIdentifierType"


class Type20(StrEnum):
    Relationship = "Relationship"


class PropRelationshipCompleteness(Enum):
    complete = "complete"
    incomplete = "incomplete"
    noAssertion = "noAssertion"


class PropRelationshipEndTime(RootModel[str]):
    model_config = ConfigDict(
        regex_engine="python-re",
    )
    root: constr(
        pattern=r"(?=^[0-9]{4}-[0-1][0-9]-[0-3][0-9]T[0-2][0-9]:[0-6][0-9]:[0-6][0-9](Z|[+-][0-9]{2}:[0-9]{2})$)(?=^\d\d\d\d-\d\d-\d\dT\d\d:\d\d:\d\dZ$)"
    )


class PropRelationshipRelationshipType(Enum):
    affects = "affects"
    amendedBy = "amendedBy"
    ancestorOf = "ancestorOf"
    availableFrom = "availableFrom"
    configures = "configures"
    contains = "contains"
    coordinatedBy = "coordinatedBy"
    copiedTo = "copiedTo"
    delegatedTo = "delegatedTo"
    dependsOn = "dependsOn"
    descendantOf = "descendantOf"
    describes = "describes"
    doesNotAffect = "doesNotAffect"
    expandsTo = "expandsTo"
    exploitCreatedBy = "exploitCreatedBy"
    fixedBy = "fixedBy"
    fixedIn = "fixedIn"
    foundBy = "foundBy"
    generates = "generates"
    hasAddedFile = "hasAddedFile"
    hasAssessmentFor = "hasAssessmentFor"
    hasAssociatedVulnerability = "hasAssociatedVulnerability"
    hasConcludedLicense = "hasConcludedLicense"
    hasDataFile = "hasDataFile"
    hasDeclaredLicense = "hasDeclaredLicense"
    hasDeletedFile = "hasDeletedFile"
    hasDependencyManifest = "hasDependencyManifest"
    hasDistributionArtifact = "hasDistributionArtifact"
    hasDocumentation = "hasDocumentation"
    hasDynamicLink = "hasDynamicLink"
    hasEvidence = "hasEvidence"
    hasExample = "hasExample"
    hasHost = "hasHost"
    hasInput = "hasInput"
    hasMetadata = "hasMetadata"
    hasOptionalComponent = "hasOptionalComponent"
    hasOptionalDependency = "hasOptionalDependency"
    hasOutput = "hasOutput"
    hasPrerequisite = "hasPrerequisite"
    hasProvidedDependency = "hasProvidedDependency"
    hasRequirement = "hasRequirement"
    hasSpecification = "hasSpecification"
    hasStaticLink = "hasStaticLink"
    hasTest = "hasTest"
    hasTestCase = "hasTestCase"
    hasVariant = "hasVariant"
    invokedBy = "invokedBy"
    modifiedBy = "modifiedBy"
    other = "other"
    packagedBy = "packagedBy"
    patchedBy = "patchedBy"
    publishedBy = "publishedBy"
    reportedBy = "reportedBy"
    republishedBy = "republishedBy"
    serializedInArtifact = "serializedInArtifact"
    testedOn = "testedOn"
    trainedOn = "trainedOn"
    underInvestigationFor = "underInvestigationFor"
    usesTool = "usesTool"


class PropRelationshipStartTime(RootModel[str]):
    model_config = ConfigDict(
        regex_engine="python-re",
    )
    root: constr(
        pattern=r"(?=^[0-9]{4}-[0-1][0-9]-[0-3][0-9]T[0-2][0-9]:[0-6][0-9]:[0-6][0-9](Z|[+-][0-9]{2}:[0-9]{2})$)(?=^\d\d\d\d-\d\d-\d\dT\d\d:\d\d:\d\dZ$)"
    )


class Type21(StrEnum):
    RelationshipCompleteness = "RelationshipCompleteness"


class Type22(StrEnum):
    RelationshipType = "RelationshipType"


class Type23(StrEnum):
    SpdxDocument = "SpdxDocument"


class Type24(StrEnum):
    SupportType = "SupportType"


class Type25(StrEnum):
    Tool = "Tool"


class Type26(StrEnum):
    dataset_ConfidentialityLevelType = "dataset_ConfidentialityLevelType"


class Type27(StrEnum):
    dataset_DatasetAvailabilityType = "dataset_DatasetAvailabilityType"


class Type28(StrEnum):
    dataset_DatasetType = "dataset_DatasetType"


class Type29(StrEnum):
    expandedlicensing_ListedLicenseException = "expandedlicensing_ListedLicenseException"


class Type30(StrEnum):
    extension_CdxPropertyEntry = "extension_CdxPropertyEntry"


class Type31(StrEnum):
    security_CvssSeverityType = "security_CvssSeverityType"


class Type32(StrEnum):
    security_ExploitCatalogType = "security_ExploitCatalogType"


class Type33(StrEnum):
    security_SsvcDecisionType = "security_SsvcDecisionType"


class Type34(StrEnum):
    security_VexJustificationType = "security_VexJustificationType"


class PropSecurityVulnAssessmentRelationshipSecurityModifiedTime(RootModel[str]):
    model_config = ConfigDict(
        regex_engine="python-re",
    )
    root: constr(
        pattern=r"(?=^[0-9]{4}-[0-1][0-9]-[0-3][0-9]T[0-2][0-9]:[0-6][0-9]:[0-6][0-9](Z|[+-][0-9]{2}:[0-9]{2})$)(?=^\d\d\d\d-\d\d-\d\dT\d\d:\d\d:\d\dZ$)"
    )


class PropSecurityVulnAssessmentRelationshipSecurityPublishedTime(RootModel[str]):
    model_config = ConfigDict(
        regex_engine="python-re",
    )
    root: constr(
        pattern=r"(?=^[0-9]{4}-[0-1][0-9]-[0-3][0-9]T[0-2][0-9]:[0-6][0-9]:[0-6][0-9](Z|[+-][0-9]{2}:[0-9]{2})$)(?=^\d\d\d\d-\d\d-\d\dT\d\d:\d\d:\d\dZ$)"
    )


class PropSecurityVulnAssessmentRelationshipSecurityWithdrawnTime(RootModel[str]):
    model_config = ConfigDict(
        regex_engine="python-re",
    )
    root: constr(
        pattern=r"(?=^[0-9]{4}-[0-1][0-9]-[0-3][0-9]T[0-2][0-9]:[0-6][0-9]:[0-6][0-9](Z|[+-][0-9]{2}:[0-9]{2})$)(?=^\d\d\d\d-\d\d-\d\dT\d\d:\d\d:\d\dZ$)"
    )


class Type35(StrEnum):
    simplelicensing_LicenseExpression = "simplelicensing_LicenseExpression"


class Type36(StrEnum):
    simplelicensing_SimpleLicensingText = "simplelicensing_SimpleLicensingText"


class Type37(StrEnum):
    software_ContentIdentifier = "software_ContentIdentifier"


class PropSoftwareContentIdentifierSoftwareContentIdentifierType(Enum):
    gitoid = "gitoid"
    swhid = "swhid"


class Type38(StrEnum):
    software_ContentIdentifierType = "software_ContentIdentifierType"


class Type39(StrEnum):
    software_FileKindType = "software_FileKindType"


class Type40(StrEnum):
    software_SbomType = "software_SbomType"


class Type41(StrEnum):
    software_SoftwarePurpose = "software_SoftwarePurpose"


class Type42(StrEnum):
    build_Build = "build_Build"


class PropBuildBuildBuildBuildEndTime(RootModel[str]):
    model_config = ConfigDict(
        regex_engine="python-re",
    )
    root: constr(
        pattern=r"(?=^[0-9]{4}-[0-1][0-9]-[0-3][0-9]T[0-2][0-9]:[0-6][0-9]:[0-6][0-9](Z|[+-][0-9]{2}:[0-9]{2})$)(?=^\d\d\d\d-\d\d-\d\dT\d\d:\d\d:\d\dZ$)"
    )


class PropBuildBuildBuildBuildStartTime(RootModel[str]):
    model_config = ConfigDict(
        regex_engine="python-re",
    )
    root: constr(
        pattern=r"(?=^[0-9]{4}-[0-1][0-9]-[0-3][0-9]T[0-2][0-9]:[0-6][0-9]:[0-6][0-9](Z|[+-][0-9]{2}:[0-9]{2})$)(?=^\d\d\d\d-\d\d-\d\dT\d\d:\d\d:\d\dZ$)"
    )


class Type43(StrEnum):
    Agent = "Agent"


class Type44(StrEnum):
    Annotation = "Annotation"


class PropAnnotationAnnotationType(Enum):
    other = "other"
    review = "review"


class PropArtifactBuiltTime(RootModel[str]):
    model_config = ConfigDict(
        regex_engine="python-re",
    )
    root: constr(
        pattern=r"(?=^[0-9]{4}-[0-1][0-9]-[0-3][0-9]T[0-2][0-9]:[0-6][0-9]:[0-6][0-9](Z|[+-][0-9]{2}:[0-9]{2})$)(?=^\d\d\d\d-\d\d-\d\dT\d\d:\d\d:\d\dZ$)"
    )


class PropArtifactReleaseTime(RootModel[str]):
    model_config = ConfigDict(
        regex_engine="python-re",
    )
    root: constr(
        pattern=r"(?=^[0-9]{4}-[0-1][0-9]-[0-3][0-9]T[0-2][0-9]:[0-6][0-9]:[0-6][0-9](Z|[+-][0-9]{2}:[0-9]{2})$)(?=^\d\d\d\d-\d\d-\d\dT\d\d:\d\d:\d\dZ$)"
    )


class PropArtifactSupportLevel(Enum):
    deployed = "deployed"
    development = "development"
    endOfSupport = "endOfSupport"
    limitedSupport = "limitedSupport"
    noAssertion = "noAssertion"
    noSupport = "noSupport"
    support = "support"


class PropArtifactValidUntilTime(RootModel[str]):
    model_config = ConfigDict(
        regex_engine="python-re",
    )
    root: constr(
        pattern=r"(?=^[0-9]{4}-[0-1][0-9]-[0-3][0-9]T[0-2][0-9]:[0-6][0-9]:[0-6][0-9](Z|[+-][0-9]{2}:[0-9]{2})$)(?=^\d\d\d\d-\d\d-\d\dT\d\d:\d\d:\d\dZ$)"
    )


class Type45(StrEnum):
    Bundle = "Bundle"


class Type46(StrEnum):
    Hash = "Hash"


class Type47(StrEnum):
    LifecycleScopedRelationship = "LifecycleScopedRelationship"


class PropLifecycleScopedRelationshipScope(Enum):
    build = "build"
    design = "design"
    development = "development"
    other = "other"
    runtime = "runtime"
    test = "test"


class Type48(StrEnum):
    Organization = "Organization"


class Type49(StrEnum):
    Person = "Person"


class Type50(StrEnum):
    SoftwareAgent = "SoftwareAgent"


class Type51(StrEnum):
    expandedlicensing_ConjunctiveLicenseSet = "expandedlicensing_ConjunctiveLicenseSet"


class Type52(StrEnum):
    expandedlicensing_CustomLicenseAddition = "expandedlicensing_CustomLicenseAddition"


class Type53(StrEnum):
    expandedlicensing_DisjunctiveLicenseSet = "expandedlicensing_DisjunctiveLicenseSet"


class Type54(StrEnum):
    expandedlicensing_IndividualLicensingInfo = "expandedlicensing_IndividualLicensingInfo"


class Type55(StrEnum):
    expandedlicensing_ListedLicense = "expandedlicensing_ListedLicense"


class Type56(StrEnum):
    expandedlicensing_OrLaterOperator = "expandedlicensing_OrLaterOperator"


class Type57(StrEnum):
    expandedlicensing_WithAdditionOperator = "expandedlicensing_WithAdditionOperator"


class Type58(StrEnum):
    extension_CdxPropertiesExtension = "extension_CdxPropertiesExtension"


class Type59(StrEnum):
    security_CvssV2VulnAssessmentRelationship = "security_CvssV2VulnAssessmentRelationship"


class Type60(StrEnum):
    security_CvssV3VulnAssessmentRelationship = "security_CvssV3VulnAssessmentRelationship"


class PropSecurityCvssV3VulnAssessmentRelationshipSecuritySeverity(Enum):
    critical = "critical"
    high = "high"
    low = "low"
    medium = "medium"
    none = "none"


class Type61(StrEnum):
    security_CvssV4VulnAssessmentRelationship = "security_CvssV4VulnAssessmentRelationship"


class Type62(StrEnum):
    security_EpssVulnAssessmentRelationship = "security_EpssVulnAssessmentRelationship"


class Type63(StrEnum):
    security_ExploitCatalogVulnAssessmentRelationship = (
        "security_ExploitCatalogVulnAssessmentRelationship"
    )


class PropSecurityExploitCatalogVulnAssessmentRelationshipSecurityCatalogType(Enum):
    kev = "kev"
    other = "other"


class Type64(StrEnum):
    security_SsvcVulnAssessmentRelationship = "security_SsvcVulnAssessmentRelationship"


class PropSecuritySsvcVulnAssessmentRelationshipSecurityDecisionType(Enum):
    act = "act"
    attend = "attend"
    track = "track"
    trackStar = "trackStar"


class Type65(StrEnum):
    security_Vulnerability = "security_Vulnerability"


class PropSecurityVulnerabilitySecurityModifiedTime(RootModel[str]):
    model_config = ConfigDict(
        regex_engine="python-re",
    )
    root: constr(
        pattern=r"(?=^[0-9]{4}-[0-1][0-9]-[0-3][0-9]T[0-2][0-9]:[0-6][0-9]:[0-6][0-9](Z|[+-][0-9]{2}:[0-9]{2})$)(?=^\d\d\d\d-\d\d-\d\dT\d\d:\d\d:\d\dZ$)"
    )


class PropSecurityVulnerabilitySecurityPublishedTime(RootModel[str]):
    model_config = ConfigDict(
        regex_engine="python-re",
    )
    root: constr(
        pattern=r"(?=^[0-9]{4}-[0-1][0-9]-[0-3][0-9]T[0-2][0-9]:[0-6][0-9]:[0-6][0-9](Z|[+-][0-9]{2}:[0-9]{2})$)(?=^\d\d\d\d-\d\d-\d\dT\d\d:\d\d:\d\dZ$)"
    )


class PropSecurityVulnerabilitySecurityWithdrawnTime(RootModel[str]):
    model_config = ConfigDict(
        regex_engine="python-re",
    )
    root: constr(
        pattern=r"(?=^[0-9]{4}-[0-1][0-9]-[0-3][0-9]T[0-2][0-9]:[0-6][0-9]:[0-6][0-9](Z|[+-][0-9]{2}:[0-9]{2})$)(?=^\d\d\d\d-\d\d-\d\dT\d\d:\d\d:\d\dZ$)"
    )


class PropSoftwareSoftwareArtifactSoftwareAdditionalPurpose(Enum):
    application = "application"
    archive = "archive"
    bom = "bom"
    configuration = "configuration"
    container = "container"
    data = "data"
    device = "device"
    deviceDriver = "deviceDriver"
    diskImage = "diskImage"
    documentation = "documentation"
    evidence = "evidence"
    executable = "executable"
    file = "file"
    filesystemImage = "filesystemImage"
    firmware = "firmware"
    framework = "framework"
    install = "install"
    library = "library"
    manifest = "manifest"
    model = "model"
    module = "module"
    operatingSystem = "operatingSystem"
    other = "other"
    patch = "patch"
    platform = "platform"
    requirement = "requirement"
    source = "source"
    specification = "specification"
    test = "test"


class Type66(StrEnum):
    Bom = "Bom"


class Type67(StrEnum):
    expandedlicensing_CustomLicense = "expandedlicensing_CustomLicense"


class Type68(StrEnum):
    security_VexAffectedVulnAssessmentRelationship = (
        "security_VexAffectedVulnAssessmentRelationship"
    )


class PropSecurityVexAffectedVulnAssessmentRelationshipSecurityActionStatementTime(RootModel[str]):
    model_config = ConfigDict(
        regex_engine="python-re",
    )
    root: constr(
        pattern=r"(?=^[0-9]{4}-[0-1][0-9]-[0-3][0-9]T[0-2][0-9]:[0-6][0-9]:[0-6][0-9](Z|[+-][0-9]{2}:[0-9]{2})$)(?=^\d\d\d\d-\d\d-\d\dT\d\d:\d\d:\d\dZ$)"
    )


class Type69(StrEnum):
    security_VexFixedVulnAssessmentRelationship = "security_VexFixedVulnAssessmentRelationship"


class Type70(StrEnum):
    security_VexNotAffectedVulnAssessmentRelationship = (
        "security_VexNotAffectedVulnAssessmentRelationship"
    )


class PropSecurityVexNotAffectedVulnAssessmentRelationshipSecurityImpactStatementTime(
    RootModel[str]
):
    model_config = ConfigDict(
        regex_engine="python-re",
    )
    root: constr(
        pattern=r"(?=^[0-9]{4}-[0-1][0-9]-[0-3][0-9]T[0-2][0-9]:[0-6][0-9]:[0-6][0-9](Z|[+-][0-9]{2}:[0-9]{2})$)(?=^\d\d\d\d-\d\d-\d\dT\d\d:\d\d:\d\dZ$)"
    )


class PropSecurityVexNotAffectedVulnAssessmentRelationshipSecurityJustificationType(Enum):
    componentNotPresent = "componentNotPresent"
    inlineMitigationsAlreadyExist = "inlineMitigationsAlreadyExist"
    vulnerableCodeCannotBeControlledByAdversary = "vulnerableCodeCannotBeControlledByAdversary"
    vulnerableCodeNotInExecutePath = "vulnerableCodeNotInExecutePath"
    vulnerableCodeNotPresent = "vulnerableCodeNotPresent"


class Type71(StrEnum):
    security_VexUnderInvestigationVulnAssessmentRelationship = (
        "security_VexUnderInvestigationVulnAssessmentRelationship"
    )


class Type72(StrEnum):
    software_File = "software_File"


class PropSoftwareFileSoftwareFileKind(Enum):
    directory = "directory"
    file = "file"


class Type73(StrEnum):
    software_Package = "software_Package"


class Type74(StrEnum):
    software_Sbom = "software_Sbom"


class PropSoftwareSbomSoftwareSbomType(Enum):
    analyzed = "analyzed"
    build = "build"
    deployed = "deployed"
    design = "design"
    runtime = "runtime"
    source = "source"


class Type75(StrEnum):
    software_Snippet = "software_Snippet"


class Type76(StrEnum):
    ai_AIPackage = "ai_AIPackage"


class PropAiAIPackageAiAutonomyType(Enum):
    no = "no"
    noAssertion = "noAssertion"
    yes = "yes"


class PropAiAIPackageAiSafetyRiskAssessment(Enum):
    high = "high"
    low = "low"
    medium = "medium"
    serious = "serious"


class Type77(StrEnum):
    dataset_DatasetPackage = "dataset_DatasetPackage"


class PropDatasetDatasetPackageDatasetConfidentialityLevel(Enum):
    amber = "amber"
    clear = "clear"
    green = "green"
    red = "red"


class PropDatasetDatasetPackageDatasetDatasetAvailability(Enum):
    clickthrough = "clickthrough"
    directDownload = "directDownload"
    query = "query"
    registration = "registration"
    scrapingScript = "scrapingScript"


class PropDatasetDatasetPackageDatasetDatasetType(Enum):
    audio = "audio"
    categorical = "categorical"
    graph = "graph"
    image = "image"
    noAssertion = "noAssertion"
    numeric = "numeric"
    other = "other"
    sensor = "sensor"
    structured = "structured"
    syntactic = "syntactic"
    text = "text"
    timeseries = "timeseries"
    timestamp = "timestamp"
    video = "video"


class Type78(Enum):
    ai_EnergyConsumption = "ai_EnergyConsumption"
    ai_EnergyConsumptionDescription = "ai_EnergyConsumptionDescription"
    ai_EnergyUnitType = "ai_EnergyUnitType"
    ai_SafetyRiskAssessmentType = "ai_SafetyRiskAssessmentType"
    AnnotationType = "AnnotationType"
    CreationInfo = "CreationInfo"
    DictionaryEntry = "DictionaryEntry"
    ExternalIdentifier = "ExternalIdentifier"
    ExternalIdentifierType = "ExternalIdentifierType"
    ExternalMap = "ExternalMap"
    ExternalRef = "ExternalRef"
    ExternalRefType = "ExternalRefType"
    HashAlgorithm = "HashAlgorithm"
    IndividualElement = "IndividualElement"
    LifecycleScopeType = "LifecycleScopeType"
    NamespaceMap = "NamespaceMap"
    PackageVerificationCode = "PackageVerificationCode"
    PositiveIntegerRange = "PositiveIntegerRange"
    PresenceType = "PresenceType"
    ProfileIdentifierType = "ProfileIdentifierType"
    Relationship = "Relationship"
    RelationshipCompleteness = "RelationshipCompleteness"
    RelationshipType = "RelationshipType"
    SpdxDocument = "SpdxDocument"
    SupportType = "SupportType"
    Tool = "Tool"
    dataset_ConfidentialityLevelType = "dataset_ConfidentialityLevelType"
    dataset_DatasetAvailabilityType = "dataset_DatasetAvailabilityType"
    dataset_DatasetType = "dataset_DatasetType"
    expandedlicensing_ListedLicenseException = "expandedlicensing_ListedLicenseException"
    extension_CdxPropertyEntry = "extension_CdxPropertyEntry"
    security_CvssSeverityType = "security_CvssSeverityType"
    security_ExploitCatalogType = "security_ExploitCatalogType"
    security_SsvcDecisionType = "security_SsvcDecisionType"
    security_VexJustificationType = "security_VexJustificationType"
    simplelicensing_LicenseExpression = "simplelicensing_LicenseExpression"
    simplelicensing_SimpleLicensingText = "simplelicensing_SimpleLicensingText"
    software_ContentIdentifier = "software_ContentIdentifier"
    software_ContentIdentifierType = "software_ContentIdentifierType"
    software_FileKindType = "software_FileKindType"
    software_SbomType = "software_SbomType"
    software_SoftwarePurpose = "software_SoftwarePurpose"
    build_Build = "build_Build"
    Agent = "Agent"
    Annotation = "Annotation"
    Bundle = "Bundle"
    Hash = "Hash"
    LifecycleScopedRelationship = "LifecycleScopedRelationship"
    Organization = "Organization"
    Person = "Person"
    SoftwareAgent = "SoftwareAgent"
    expandedlicensing_ConjunctiveLicenseSet = "expandedlicensing_ConjunctiveLicenseSet"
    expandedlicensing_CustomLicenseAddition = "expandedlicensing_CustomLicenseAddition"
    expandedlicensing_DisjunctiveLicenseSet = "expandedlicensing_DisjunctiveLicenseSet"
    expandedlicensing_IndividualLicensingInfo = "expandedlicensing_IndividualLicensingInfo"
    expandedlicensing_ListedLicense = "expandedlicensing_ListedLicense"
    expandedlicensing_OrLaterOperator = "expandedlicensing_OrLaterOperator"
    expandedlicensing_WithAdditionOperator = "expandedlicensing_WithAdditionOperator"
    extension_CdxPropertiesExtension = "extension_CdxPropertiesExtension"
    security_CvssV2VulnAssessmentRelationship = "security_CvssV2VulnAssessmentRelationship"
    security_CvssV3VulnAssessmentRelationship = "security_CvssV3VulnAssessmentRelationship"
    security_CvssV4VulnAssessmentRelationship = "security_CvssV4VulnAssessmentRelationship"
    security_EpssVulnAssessmentRelationship = "security_EpssVulnAssessmentRelationship"
    security_ExploitCatalogVulnAssessmentRelationship = (
        "security_ExploitCatalogVulnAssessmentRelationship"
    )
    security_SsvcVulnAssessmentRelationship = "security_SsvcVulnAssessmentRelationship"
    security_Vulnerability = "security_Vulnerability"
    Bom = "Bom"
    expandedlicensing_CustomLicense = "expandedlicensing_CustomLicense"
    security_VexAffectedVulnAssessmentRelationship = (
        "security_VexAffectedVulnAssessmentRelationship"
    )
    security_VexFixedVulnAssessmentRelationship = "security_VexFixedVulnAssessmentRelationship"
    security_VexNotAffectedVulnAssessmentRelationship = (
        "security_VexNotAffectedVulnAssessmentRelationship"
    )
    security_VexUnderInvestigationVulnAssessmentRelationship = (
        "security_VexUnderInvestigationVulnAssessmentRelationship"
    )
    software_File = "software_File"
    software_Package = "software_Package"
    software_Sbom = "software_Sbom"
    software_Snippet = "software_Snippet"
    ai_AIPackage = "ai_AIPackage"
    dataset_DatasetPackage = "dataset_DatasetPackage"


class SHACLClass(BaseModel):
    model_config = ConfigDict(
        regex_engine="python-re",
    )
    type: Type78 | constr(pattern=r"^(?!_:).+:.+")


class AiEnergyConsumptionDescriptionProps(SHACLClass):
    ai_energyQuantity: float | constr(pattern=r"^-?[0-9]+(\.[0-9]*)?$")
    ai_energyUnit: PropAiEnergyConsumptionDescriptionAiEnergyUnit


class AiEnergyUnitTypeProps(SHACLClass):
    pass


class AiSafetyRiskAssessmentTypeProps(AiEnergyUnitTypeProps):
    pass


class AnnotationTypeProps(AiEnergyUnitTypeProps):
    pass


class DictionaryEntryProps(SHACLClass):
    key: str
    value: str | None = None


class ExternalIdentifierTypeProps(AiEnergyUnitTypeProps):
    pass


class ExternalRefProps(SHACLClass):
    comment: str | None = None
    contentType: constr(pattern=r"^[^\/]+\/[^\/]+$") | None = None
    externalRefType: PropExternalRefExternalRefType | None = None
    locator: list[str] | None = None


class ExternalRefTypeProps(AiEnergyUnitTypeProps):
    pass


class HashAlgorithmProps(AiEnergyUnitTypeProps):
    pass


class IntegrityMethodProps(SHACLClass):
    comment: str | None = None


class LifecycleScopeTypeProps(AiEnergyUnitTypeProps):
    pass


class PackageVerificationCodeProps(IntegrityMethodProps):
    algorithm: PropPackageVerificationCodeAlgorithm
    hashValue: str
    packageVerificationCodeExcludedFile: list[str] | None = None


class PositiveIntegerRangeProps(SHACLClass):
    beginIntegerRange: conint(ge=1)
    endIntegerRange: conint(ge=1)


class PresenceTypeProps(AiEnergyUnitTypeProps):
    pass


class ProfileIdentifierTypeProps(AiEnergyUnitTypeProps):
    pass


class RelationshipCompletenessProps(AiEnergyUnitTypeProps):
    pass


class RelationshipTypeProps(AiEnergyUnitTypeProps):
    pass


class SupportTypeProps(AiEnergyUnitTypeProps):
    pass


class DatasetConfidentialityLevelTypeProps(AiEnergyUnitTypeProps):
    pass


class DatasetDatasetAvailabilityTypeProps(AiEnergyUnitTypeProps):
    pass


class DatasetDatasetTypeProps(AiEnergyUnitTypeProps):
    pass


class ExtensionCdxPropertyEntryProps(SHACLClass):
    extension_cdxPropName: str
    extension_cdxPropValue: str | None = None


class ExtensionExtensionProps(AiEnergyUnitTypeProps):
    pass


class SecurityCvssSeverityTypeProps(AiEnergyUnitTypeProps):
    pass


class SecurityExploitCatalogTypeProps(AiEnergyUnitTypeProps):
    pass


class SecuritySsvcDecisionTypeProps(AiEnergyUnitTypeProps):
    pass


class SecurityVexJustificationTypeProps(AiEnergyUnitTypeProps):
    pass


class SoftwareContentIdentifierTypeProps(AiEnergyUnitTypeProps):
    pass


class SoftwareFileKindTypeProps(AiEnergyUnitTypeProps):
    pass


class SoftwareSbomTypeProps(AiEnergyUnitTypeProps):
    pass


class SoftwareSoftwarePurposeProps(AiEnergyUnitTypeProps):
    pass


class HashProps(IntegrityMethodProps):
    algorithm: PropPackageVerificationCodeAlgorithm
    hashValue: str


DatasetDatasetType1 = TypeAliasType(
    "DatasetDatasetType1",
    Annotated[list[PropDatasetDatasetPackageDatasetDatasetType], Field(min_length=1)],
)


class AiEnergyConsumptionDescription(AiEnergyConsumptionDescriptionProps):
    model_config = ConfigDict(
        regex_engine="python-re",
    )
    field_id: constr(pattern=r"^(?!_:).+:.+") | constr(pattern=r"^_:.+") | None = Field(
        None, alias="@id"
    )
    type: Type1


class AiEnergyUnitType(AiEnergyUnitTypeProps):
    model_config = ConfigDict(
        regex_engine="python-re",
    )
    field_id: constr(pattern=r"^(?!_:).+:.+") | constr(pattern=r"^_:.+") | None = Field(
        None, alias="@id"
    )
    type: Type2


class AiEnergyUnitTypeDerived(
    RootModel[
        AiEnergyUnitType
        | Literal["spdx:AI/EnergyUnitType/kilowattHour"]
        | Literal["spdx:AI/EnergyUnitType/megajoule"]
        | Literal["spdx:AI/EnergyUnitType/other"]
        | str
    ]
):
    model_config = ConfigDict(
        regex_engine="python-re",
    )
    root: (
        AiEnergyUnitType
        | Literal["spdx:AI/EnergyUnitType/kilowattHour"]
        | Literal["spdx:AI/EnergyUnitType/megajoule"]
        | Literal["spdx:AI/EnergyUnitType/other"]
        | constr(pattern=r"^(?!_:).+:.+")
        | constr(pattern=r"^_:.+")
    )


class AiSafetyRiskAssessmentType(AiSafetyRiskAssessmentTypeProps):
    model_config = ConfigDict(
        regex_engine="python-re",
    )
    field_id: constr(pattern=r"^(?!_:).+:.+") | constr(pattern=r"^_:.+") | None = Field(
        None, alias="@id"
    )
    type: Type3


class AiSafetyRiskAssessmentTypeDerived(
    RootModel[
        AiSafetyRiskAssessmentType
        | Literal["spdx:AI/SafetyRiskAssessmentType/high"]
        | Literal["spdx:AI/SafetyRiskAssessmentType/low"]
        | Literal["spdx:AI/SafetyRiskAssessmentType/medium"]
        | Literal["spdx:AI/SafetyRiskAssessmentType/serious"]
        | str
    ]
):
    model_config = ConfigDict(
        regex_engine="python-re",
    )
    root: (
        AiSafetyRiskAssessmentType
        | Literal["spdx:AI/SafetyRiskAssessmentType/high"]
        | Literal["spdx:AI/SafetyRiskAssessmentType/low"]
        | Literal["spdx:AI/SafetyRiskAssessmentType/medium"]
        | Literal["spdx:AI/SafetyRiskAssessmentType/serious"]
        | constr(pattern=r"^(?!_:).+:.+")
        | constr(pattern=r"^_:.+")
    )


class AnnotationType(AnnotationTypeProps):
    model_config = ConfigDict(
        regex_engine="python-re",
    )
    field_id: constr(pattern=r"^(?!_:).+:.+") | constr(pattern=r"^_:.+") | None = Field(
        None, alias="@id"
    )
    type: Type4


class AnnotationTypeDerived(
    RootModel[
        AnnotationType
        | Literal["spdx:Core/AnnotationType/other"]
        | Literal["spdx:Core/AnnotationType/review"]
        | str
    ]
):
    model_config = ConfigDict(
        regex_engine="python-re",
    )
    root: (
        AnnotationType
        | Literal["spdx:Core/AnnotationType/other"]
        | Literal["spdx:Core/AnnotationType/review"]
        | constr(pattern=r"^(?!_:).+:.+")
        | constr(pattern=r"^_:.+")
    )


class DictionaryEntry(DictionaryEntryProps):
    model_config = ConfigDict(
        regex_engine="python-re",
    )
    field_id: constr(pattern=r"^(?!_:).+:.+") | constr(pattern=r"^_:.+") | None = Field(
        None, alias="@id"
    )
    type: Type6


class ExternalIdentifierProps(SHACLClass):
    comment: str | None = None
    externalIdentifierType: PropExternalIdentifierExternalIdentifierType
    identifier: str
    identifierLocator: list[str] | None = None
    issuingAuthority: str | None = None


class ExternalIdentifierType(ExternalIdentifierTypeProps):
    model_config = ConfigDict(
        regex_engine="python-re",
    )
    field_id: constr(pattern=r"^(?!_:).+:.+") | constr(pattern=r"^_:.+") | None = Field(
        None, alias="@id"
    )
    type: Type8


class ExternalIdentifierTypeDerived(
    RootModel[
        ExternalIdentifierType
        | Literal["spdx:Core/ExternalIdentifierType/cpe22"]
        | Literal["spdx:Core/ExternalIdentifierType/cpe23"]
        | Literal["spdx:Core/ExternalIdentifierType/cve"]
        | Literal["spdx:Core/ExternalIdentifierType/email"]
        | Literal["spdx:Core/ExternalIdentifierType/gitoid"]
        | Literal["spdx:Core/ExternalIdentifierType/other"]
        | Literal["spdx:Core/ExternalIdentifierType/packageUrl"]
        | Literal["spdx:Core/ExternalIdentifierType/securityOther"]
        | Literal["spdx:Core/ExternalIdentifierType/swhid"]
        | Literal["spdx:Core/ExternalIdentifierType/swid"]
        | Literal["spdx:Core/ExternalIdentifierType/urlScheme"]
        | str
    ]
):
    model_config = ConfigDict(
        regex_engine="python-re",
    )
    root: (
        ExternalIdentifierType
        | Literal["spdx:Core/ExternalIdentifierType/cpe22"]
        | Literal["spdx:Core/ExternalIdentifierType/cpe23"]
        | Literal["spdx:Core/ExternalIdentifierType/cve"]
        | Literal["spdx:Core/ExternalIdentifierType/email"]
        | Literal["spdx:Core/ExternalIdentifierType/gitoid"]
        | Literal["spdx:Core/ExternalIdentifierType/other"]
        | Literal["spdx:Core/ExternalIdentifierType/packageUrl"]
        | Literal["spdx:Core/ExternalIdentifierType/securityOther"]
        | Literal["spdx:Core/ExternalIdentifierType/swhid"]
        | Literal["spdx:Core/ExternalIdentifierType/swid"]
        | Literal["spdx:Core/ExternalIdentifierType/urlScheme"]
        | constr(pattern=r"^(?!_:).+:.+")
        | constr(pattern=r"^_:.+")
    )


class ExternalRef(ExternalRefProps):
    model_config = ConfigDict(
        regex_engine="python-re",
    )
    field_id: constr(pattern=r"^(?!_:).+:.+") | constr(pattern=r"^_:.+") | None = Field(
        None, alias="@id"
    )
    type: Type10


class ExternalRefType(ExternalRefTypeProps):
    model_config = ConfigDict(
        regex_engine="python-re",
    )
    field_id: constr(pattern=r"^(?!_:).+:.+") | constr(pattern=r"^_:.+") | None = Field(
        None, alias="@id"
    )
    type: Type11


class ExternalRefTypeDerived(
    RootModel[
        ExternalRefType
        | Literal["spdx:Core/ExternalRefType/altDownloadLocation"]
        | Literal["spdx:Core/ExternalRefType/altWebPage"]
        | Literal["spdx:Core/ExternalRefType/binaryArtifact"]
        | Literal["spdx:Core/ExternalRefType/bower"]
        | Literal["spdx:Core/ExternalRefType/buildMeta"]
        | Literal["spdx:Core/ExternalRefType/buildSystem"]
        | Literal["spdx:Core/ExternalRefType/certificationReport"]
        | Literal["spdx:Core/ExternalRefType/chat"]
        | Literal["spdx:Core/ExternalRefType/componentAnalysisReport"]
        | Literal["spdx:Core/ExternalRefType/cwe"]
        | Literal["spdx:Core/ExternalRefType/documentation"]
        | Literal["spdx:Core/ExternalRefType/dynamicAnalysisReport"]
        | Literal["spdx:Core/ExternalRefType/eolNotice"]
        | Literal["spdx:Core/ExternalRefType/exportControlAssessment"]
        | Literal["spdx:Core/ExternalRefType/funding"]
        | Literal["spdx:Core/ExternalRefType/issueTracker"]
        | Literal["spdx:Core/ExternalRefType/license"]
        | Literal["spdx:Core/ExternalRefType/mailingList"]
        | Literal["spdx:Core/ExternalRefType/mavenCentral"]
        | Literal["spdx:Core/ExternalRefType/metrics"]
        | Literal["spdx:Core/ExternalRefType/npm"]
        | Literal["spdx:Core/ExternalRefType/nuget"]
        | Literal["spdx:Core/ExternalRefType/other"]
        | Literal["spdx:Core/ExternalRefType/privacyAssessment"]
        | Literal["spdx:Core/ExternalRefType/productMetadata"]
        | Literal["spdx:Core/ExternalRefType/purchaseOrder"]
        | Literal["spdx:Core/ExternalRefType/qualityAssessmentReport"]
        | Literal["spdx:Core/ExternalRefType/releaseHistory"]
        | Literal["spdx:Core/ExternalRefType/releaseNotes"]
        | Literal["spdx:Core/ExternalRefType/riskAssessment"]
        | Literal["spdx:Core/ExternalRefType/runtimeAnalysisReport"]
        | Literal["spdx:Core/ExternalRefType/secureSoftwareAttestation"]
        | Literal["spdx:Core/ExternalRefType/securityAdversaryModel"]
        | Literal["spdx:Core/ExternalRefType/securityAdvisory"]
        | Literal["spdx:Core/ExternalRefType/securityFix"]
        | Literal["spdx:Core/ExternalRefType/securityOther"]
        | Literal["spdx:Core/ExternalRefType/securityPenTestReport"]
        | Literal["spdx:Core/ExternalRefType/securityPolicy"]
        | Literal["spdx:Core/ExternalRefType/securityThreatModel"]
        | Literal["spdx:Core/ExternalRefType/socialMedia"]
        | Literal["spdx:Core/ExternalRefType/sourceArtifact"]
        | Literal["spdx:Core/ExternalRefType/staticAnalysisReport"]
        | Literal["spdx:Core/ExternalRefType/support"]
        | Literal["spdx:Core/ExternalRefType/vcs"]
        | Literal["spdx:Core/ExternalRefType/vulnerabilityDisclosureReport"]
        | Literal["spdx:Core/ExternalRefType/vulnerabilityExploitabilityAssessment"]
        | str
    ]
):
    model_config = ConfigDict(
        regex_engine="python-re",
    )
    root: (
        ExternalRefType
        | Literal["spdx:Core/ExternalRefType/altDownloadLocation"]
        | Literal["spdx:Core/ExternalRefType/altWebPage"]
        | Literal["spdx:Core/ExternalRefType/binaryArtifact"]
        | Literal["spdx:Core/ExternalRefType/bower"]
        | Literal["spdx:Core/ExternalRefType/buildMeta"]
        | Literal["spdx:Core/ExternalRefType/buildSystem"]
        | Literal["spdx:Core/ExternalRefType/certificationReport"]
        | Literal["spdx:Core/ExternalRefType/chat"]
        | Literal["spdx:Core/ExternalRefType/componentAnalysisReport"]
        | Literal["spdx:Core/ExternalRefType/cwe"]
        | Literal["spdx:Core/ExternalRefType/documentation"]
        | Literal["spdx:Core/ExternalRefType/dynamicAnalysisReport"]
        | Literal["spdx:Core/ExternalRefType/eolNotice"]
        | Literal["spdx:Core/ExternalRefType/exportControlAssessment"]
        | Literal["spdx:Core/ExternalRefType/funding"]
        | Literal["spdx:Core/ExternalRefType/issueTracker"]
        | Literal["spdx:Core/ExternalRefType/license"]
        | Literal["spdx:Core/ExternalRefType/mailingList"]
        | Literal["spdx:Core/ExternalRefType/mavenCentral"]
        | Literal["spdx:Core/ExternalRefType/metrics"]
        | Literal["spdx:Core/ExternalRefType/npm"]
        | Literal["spdx:Core/ExternalRefType/nuget"]
        | Literal["spdx:Core/ExternalRefType/other"]
        | Literal["spdx:Core/ExternalRefType/privacyAssessment"]
        | Literal["spdx:Core/ExternalRefType/productMetadata"]
        | Literal["spdx:Core/ExternalRefType/purchaseOrder"]
        | Literal["spdx:Core/ExternalRefType/qualityAssessmentReport"]
        | Literal["spdx:Core/ExternalRefType/releaseHistory"]
        | Literal["spdx:Core/ExternalRefType/releaseNotes"]
        | Literal["spdx:Core/ExternalRefType/riskAssessment"]
        | Literal["spdx:Core/ExternalRefType/runtimeAnalysisReport"]
        | Literal["spdx:Core/ExternalRefType/secureSoftwareAttestation"]
        | Literal["spdx:Core/ExternalRefType/securityAdversaryModel"]
        | Literal["spdx:Core/ExternalRefType/securityAdvisory"]
        | Literal["spdx:Core/ExternalRefType/securityFix"]
        | Literal["spdx:Core/ExternalRefType/securityOther"]
        | Literal["spdx:Core/ExternalRefType/securityPenTestReport"]
        | Literal["spdx:Core/ExternalRefType/securityPolicy"]
        | Literal["spdx:Core/ExternalRefType/securityThreatModel"]
        | Literal["spdx:Core/ExternalRefType/socialMedia"]
        | Literal["spdx:Core/ExternalRefType/sourceArtifact"]
        | Literal["spdx:Core/ExternalRefType/staticAnalysisReport"]
        | Literal["spdx:Core/ExternalRefType/support"]
        | Literal["spdx:Core/ExternalRefType/vcs"]
        | Literal["spdx:Core/ExternalRefType/vulnerabilityDisclosureReport"]
        | Literal["spdx:Core/ExternalRefType/vulnerabilityExploitabilityAssessment"]
        | constr(pattern=r"^(?!_:).+:.+")
        | constr(pattern=r"^_:.+")
    )


class HashAlgorithm(HashAlgorithmProps):
    model_config = ConfigDict(
        regex_engine="python-re",
    )
    field_id: constr(pattern=r"^(?!_:).+:.+") | constr(pattern=r"^_:.+") | None = Field(
        None, alias="@id"
    )
    type: Type12


class HashAlgorithmDerived(
    RootModel[
        HashAlgorithm
        | Literal["spdx:Core/HashAlgorithm/adler32"]
        | Literal["spdx:Core/HashAlgorithm/blake2b256"]
        | Literal["spdx:Core/HashAlgorithm/blake2b384"]
        | Literal["spdx:Core/HashAlgorithm/blake2b512"]
        | Literal["spdx:Core/HashAlgorithm/blake3"]
        | Literal["spdx:Core/HashAlgorithm/crystalsDilithium"]
        | Literal["spdx:Core/HashAlgorithm/crystalsKyber"]
        | Literal["spdx:Core/HashAlgorithm/falcon"]
        | Literal["spdx:Core/HashAlgorithm/md2"]
        | Literal["spdx:Core/HashAlgorithm/md4"]
        | Literal["spdx:Core/HashAlgorithm/md5"]
        | Literal["spdx:Core/HashAlgorithm/md6"]
        | Literal["spdx:Core/HashAlgorithm/other"]
        | Literal["spdx:Core/HashAlgorithm/sha1"]
        | Literal["spdx:Core/HashAlgorithm/sha224"]
        | Literal["spdx:Core/HashAlgorithm/sha256"]
        | Literal["spdx:Core/HashAlgorithm/sha384"]
        | Literal["spdx:Core/HashAlgorithm/sha3_224"]
        | Literal["spdx:Core/HashAlgorithm/sha3_256"]
        | Literal["spdx:Core/HashAlgorithm/sha3_384"]
        | Literal["spdx:Core/HashAlgorithm/sha3_512"]
        | Literal["spdx:Core/HashAlgorithm/sha512"]
        | str
    ]
):
    model_config = ConfigDict(
        regex_engine="python-re",
    )
    root: (
        HashAlgorithm
        | Literal["spdx:Core/HashAlgorithm/adler32"]
        | Literal["spdx:Core/HashAlgorithm/blake2b256"]
        | Literal["spdx:Core/HashAlgorithm/blake2b384"]
        | Literal["spdx:Core/HashAlgorithm/blake2b512"]
        | Literal["spdx:Core/HashAlgorithm/blake3"]
        | Literal["spdx:Core/HashAlgorithm/crystalsDilithium"]
        | Literal["spdx:Core/HashAlgorithm/crystalsKyber"]
        | Literal["spdx:Core/HashAlgorithm/falcon"]
        | Literal["spdx:Core/HashAlgorithm/md2"]
        | Literal["spdx:Core/HashAlgorithm/md4"]
        | Literal["spdx:Core/HashAlgorithm/md5"]
        | Literal["spdx:Core/HashAlgorithm/md6"]
        | Literal["spdx:Core/HashAlgorithm/other"]
        | Literal["spdx:Core/HashAlgorithm/sha1"]
        | Literal["spdx:Core/HashAlgorithm/sha224"]
        | Literal["spdx:Core/HashAlgorithm/sha256"]
        | Literal["spdx:Core/HashAlgorithm/sha384"]
        | Literal["spdx:Core/HashAlgorithm/sha3_224"]
        | Literal["spdx:Core/HashAlgorithm/sha3_256"]
        | Literal["spdx:Core/HashAlgorithm/sha3_384"]
        | Literal["spdx:Core/HashAlgorithm/sha3_512"]
        | Literal["spdx:Core/HashAlgorithm/sha512"]
        | constr(pattern=r"^(?!_:).+:.+")
        | constr(pattern=r"^_:.+")
    )


class LifecycleScopeType(LifecycleScopeTypeProps):
    model_config = ConfigDict(
        regex_engine="python-re",
    )
    field_id: constr(pattern=r"^(?!_:).+:.+") | constr(pattern=r"^_:.+") | None = Field(
        None, alias="@id"
    )
    type: Type14


class LifecycleScopeTypeDerived(
    RootModel[
        LifecycleScopeType
        | Literal["spdx:Core/LifecycleScopeType/build"]
        | Literal["spdx:Core/LifecycleScopeType/design"]
        | Literal["spdx:Core/LifecycleScopeType/development"]
        | Literal["spdx:Core/LifecycleScopeType/other"]
        | Literal["spdx:Core/LifecycleScopeType/runtime"]
        | Literal["spdx:Core/LifecycleScopeType/test"]
        | str
    ]
):
    model_config = ConfigDict(
        regex_engine="python-re",
    )
    root: (
        LifecycleScopeType
        | Literal["spdx:Core/LifecycleScopeType/build"]
        | Literal["spdx:Core/LifecycleScopeType/design"]
        | Literal["spdx:Core/LifecycleScopeType/development"]
        | Literal["spdx:Core/LifecycleScopeType/other"]
        | Literal["spdx:Core/LifecycleScopeType/runtime"]
        | Literal["spdx:Core/LifecycleScopeType/test"]
        | constr(pattern=r"^(?!_:).+:.+")
        | constr(pattern=r"^_:.+")
    )


class NamespaceMapProps(SHACLClass):
    namespace: str
    prefix: str


class PackageVerificationCode(PackageVerificationCodeProps):
    model_config = ConfigDict(
        regex_engine="python-re",
    )
    field_id: constr(pattern=r"^(?!_:).+:.+") | constr(pattern=r"^_:.+") | None = Field(
        None, alias="@id"
    )
    type: Type16


class PackageVerificationCodeDerived(RootModel[PackageVerificationCode | str]):
    model_config = ConfigDict(
        regex_engine="python-re",
    )
    root: PackageVerificationCode | constr(pattern=r"^(?!_:).+:.+") | constr(pattern=r"^_:.+")


class PositiveIntegerRange(PositiveIntegerRangeProps):
    model_config = ConfigDict(
        regex_engine="python-re",
    )
    field_id: constr(pattern=r"^(?!_:).+:.+") | constr(pattern=r"^_:.+") | None = Field(
        None, alias="@id"
    )
    type: Type17


class PresenceType(PresenceTypeProps):
    model_config = ConfigDict(
        regex_engine="python-re",
    )
    field_id: constr(pattern=r"^(?!_:).+:.+") | constr(pattern=r"^_:.+") | None = Field(
        None, alias="@id"
    )
    type: Type18


class PresenceTypeDerived(
    RootModel[
        PresenceType
        | Literal["spdx:Core/PresenceType/no"]
        | Literal["spdx:Core/PresenceType/noAssertion"]
        | Literal["spdx:Core/PresenceType/yes"]
        | str
    ]
):
    model_config = ConfigDict(
        regex_engine="python-re",
    )
    root: (
        PresenceType
        | Literal["spdx:Core/PresenceType/no"]
        | Literal["spdx:Core/PresenceType/noAssertion"]
        | Literal["spdx:Core/PresenceType/yes"]
        | constr(pattern=r"^(?!_:).+:.+")
        | constr(pattern=r"^_:.+")
    )


class ProfileIdentifierType(ProfileIdentifierTypeProps):
    model_config = ConfigDict(
        regex_engine="python-re",
    )
    field_id: constr(pattern=r"^(?!_:).+:.+") | constr(pattern=r"^_:.+") | None = Field(
        None, alias="@id"
    )
    type: Type19


class ProfileIdentifierTypeDerived(
    RootModel[
        ProfileIdentifierType
        | Literal["spdx:Core/ProfileIdentifierType/ai"]
        | Literal["spdx:Core/ProfileIdentifierType/build"]
        | Literal["spdx:Core/ProfileIdentifierType/core"]
        | Literal["spdx:Core/ProfileIdentifierType/dataset"]
        | Literal["spdx:Core/ProfileIdentifierType/expandedLicensing"]
        | Literal["spdx:Core/ProfileIdentifierType/extension"]
        | Literal["spdx:Core/ProfileIdentifierType/lite"]
        | Literal["spdx:Core/ProfileIdentifierType/security"]
        | Literal["spdx:Core/ProfileIdentifierType/simpleLicensing"]
        | Literal["spdx:Core/ProfileIdentifierType/software"]
        | str
    ]
):
    model_config = ConfigDict(
        regex_engine="python-re",
    )
    root: (
        ProfileIdentifierType
        | Literal["spdx:Core/ProfileIdentifierType/ai"]
        | Literal["spdx:Core/ProfileIdentifierType/build"]
        | Literal["spdx:Core/ProfileIdentifierType/core"]
        | Literal["spdx:Core/ProfileIdentifierType/dataset"]
        | Literal["spdx:Core/ProfileIdentifierType/expandedLicensing"]
        | Literal["spdx:Core/ProfileIdentifierType/extension"]
        | Literal["spdx:Core/ProfileIdentifierType/lite"]
        | Literal["spdx:Core/ProfileIdentifierType/security"]
        | Literal["spdx:Core/ProfileIdentifierType/simpleLicensing"]
        | Literal["spdx:Core/ProfileIdentifierType/software"]
        | constr(pattern=r"^(?!_:).+:.+")
        | constr(pattern=r"^_:.+")
    )


class RelationshipCompleteness(RelationshipCompletenessProps):
    model_config = ConfigDict(
        regex_engine="python-re",
    )
    field_id: constr(pattern=r"^(?!_:).+:.+") | constr(pattern=r"^_:.+") | None = Field(
        None, alias="@id"
    )
    type: Type21


class RelationshipCompletenessDerived(
    RootModel[
        RelationshipCompleteness
        | Literal["spdx:Core/RelationshipCompleteness/complete"]
        | Literal["spdx:Core/RelationshipCompleteness/incomplete"]
        | Literal["spdx:Core/RelationshipCompleteness/noAssertion"]
        | str
    ]
):
    model_config = ConfigDict(
        regex_engine="python-re",
    )
    root: (
        RelationshipCompleteness
        | Literal["spdx:Core/RelationshipCompleteness/complete"]
        | Literal["spdx:Core/RelationshipCompleteness/incomplete"]
        | Literal["spdx:Core/RelationshipCompleteness/noAssertion"]
        | constr(pattern=r"^(?!_:).+:.+")
        | constr(pattern=r"^_:.+")
    )


class RelationshipType(RelationshipTypeProps):
    model_config = ConfigDict(
        regex_engine="python-re",
    )
    field_id: constr(pattern=r"^(?!_:).+:.+") | constr(pattern=r"^_:.+") | None = Field(
        None, alias="@id"
    )
    type: Type22


class RelationshipTypeDerived(
    RootModel[
        RelationshipType
        | Literal["spdx:Core/RelationshipType/affects"]
        | Literal["spdx:Core/RelationshipType/amendedBy"]
        | Literal["spdx:Core/RelationshipType/ancestorOf"]
        | Literal["spdx:Core/RelationshipType/availableFrom"]
        | Literal["spdx:Core/RelationshipType/configures"]
        | Literal["spdx:Core/RelationshipType/contains"]
        | Literal["spdx:Core/RelationshipType/coordinatedBy"]
        | Literal["spdx:Core/RelationshipType/copiedTo"]
        | Literal["spdx:Core/RelationshipType/delegatedTo"]
        | Literal["spdx:Core/RelationshipType/dependsOn"]
        | Literal["spdx:Core/RelationshipType/descendantOf"]
        | Literal["spdx:Core/RelationshipType/describes"]
        | Literal["spdx:Core/RelationshipType/doesNotAffect"]
        | Literal["spdx:Core/RelationshipType/expandsTo"]
        | Literal["spdx:Core/RelationshipType/exploitCreatedBy"]
        | Literal["spdx:Core/RelationshipType/fixedBy"]
        | Literal["spdx:Core/RelationshipType/fixedIn"]
        | Literal["spdx:Core/RelationshipType/foundBy"]
        | Literal["spdx:Core/RelationshipType/generates"]
        | Literal["spdx:Core/RelationshipType/hasAddedFile"]
        | Literal["spdx:Core/RelationshipType/hasAssessmentFor"]
        | Literal["spdx:Core/RelationshipType/hasAssociatedVulnerability"]
        | Literal["spdx:Core/RelationshipType/hasConcludedLicense"]
        | Literal["spdx:Core/RelationshipType/hasDataFile"]
        | Literal["spdx:Core/RelationshipType/hasDeclaredLicense"]
        | Literal["spdx:Core/RelationshipType/hasDeletedFile"]
        | Literal["spdx:Core/RelationshipType/hasDependencyManifest"]
        | Literal["spdx:Core/RelationshipType/hasDistributionArtifact"]
        | Literal["spdx:Core/RelationshipType/hasDocumentation"]
        | Literal["spdx:Core/RelationshipType/hasDynamicLink"]
        | Literal["spdx:Core/RelationshipType/hasEvidence"]
        | Literal["spdx:Core/RelationshipType/hasExample"]
        | Literal["spdx:Core/RelationshipType/hasHost"]
        | Literal["spdx:Core/RelationshipType/hasInput"]
        | Literal["spdx:Core/RelationshipType/hasMetadata"]
        | Literal["spdx:Core/RelationshipType/hasOptionalComponent"]
        | Literal["spdx:Core/RelationshipType/hasOptionalDependency"]
        | Literal["spdx:Core/RelationshipType/hasOutput"]
        | Literal["spdx:Core/RelationshipType/hasPrerequisite"]
        | Literal["spdx:Core/RelationshipType/hasProvidedDependency"]
        | Literal["spdx:Core/RelationshipType/hasRequirement"]
        | Literal["spdx:Core/RelationshipType/hasSpecification"]
        | Literal["spdx:Core/RelationshipType/hasStaticLink"]
        | Literal["spdx:Core/RelationshipType/hasTest"]
        | Literal["spdx:Core/RelationshipType/hasTestCase"]
        | Literal["spdx:Core/RelationshipType/hasVariant"]
        | Literal["spdx:Core/RelationshipType/invokedBy"]
        | Literal["spdx:Core/RelationshipType/modifiedBy"]
        | Literal["spdx:Core/RelationshipType/other"]
        | Literal["spdx:Core/RelationshipType/packagedBy"]
        | Literal["spdx:Core/RelationshipType/patchedBy"]
        | Literal["spdx:Core/RelationshipType/publishedBy"]
        | Literal["spdx:Core/RelationshipType/reportedBy"]
        | Literal["spdx:Core/RelationshipType/republishedBy"]
        | Literal["spdx:Core/RelationshipType/serializedInArtifact"]
        | Literal["spdx:Core/RelationshipType/testedOn"]
        | Literal["spdx:Core/RelationshipType/trainedOn"]
        | Literal["spdx:Core/RelationshipType/underInvestigationFor"]
        | Literal["spdx:Core/RelationshipType/usesTool"]
        | str
    ]
):
    model_config = ConfigDict(
        regex_engine="python-re",
    )
    root: (
        RelationshipType
        | Literal["spdx:Core/RelationshipType/affects"]
        | Literal["spdx:Core/RelationshipType/amendedBy"]
        | Literal["spdx:Core/RelationshipType/ancestorOf"]
        | Literal["spdx:Core/RelationshipType/availableFrom"]
        | Literal["spdx:Core/RelationshipType/configures"]
        | Literal["spdx:Core/RelationshipType/contains"]
        | Literal["spdx:Core/RelationshipType/coordinatedBy"]
        | Literal["spdx:Core/RelationshipType/copiedTo"]
        | Literal["spdx:Core/RelationshipType/delegatedTo"]
        | Literal["spdx:Core/RelationshipType/dependsOn"]
        | Literal["spdx:Core/RelationshipType/descendantOf"]
        | Literal["spdx:Core/RelationshipType/describes"]
        | Literal["spdx:Core/RelationshipType/doesNotAffect"]
        | Literal["spdx:Core/RelationshipType/expandsTo"]
        | Literal["spdx:Core/RelationshipType/exploitCreatedBy"]
        | Literal["spdx:Core/RelationshipType/fixedBy"]
        | Literal["spdx:Core/RelationshipType/fixedIn"]
        | Literal["spdx:Core/RelationshipType/foundBy"]
        | Literal["spdx:Core/RelationshipType/generates"]
        | Literal["spdx:Core/RelationshipType/hasAddedFile"]
        | Literal["spdx:Core/RelationshipType/hasAssessmentFor"]
        | Literal["spdx:Core/RelationshipType/hasAssociatedVulnerability"]
        | Literal["spdx:Core/RelationshipType/hasConcludedLicense"]
        | Literal["spdx:Core/RelationshipType/hasDataFile"]
        | Literal["spdx:Core/RelationshipType/hasDeclaredLicense"]
        | Literal["spdx:Core/RelationshipType/hasDeletedFile"]
        | Literal["spdx:Core/RelationshipType/hasDependencyManifest"]
        | Literal["spdx:Core/RelationshipType/hasDistributionArtifact"]
        | Literal["spdx:Core/RelationshipType/hasDocumentation"]
        | Literal["spdx:Core/RelationshipType/hasDynamicLink"]
        | Literal["spdx:Core/RelationshipType/hasEvidence"]
        | Literal["spdx:Core/RelationshipType/hasExample"]
        | Literal["spdx:Core/RelationshipType/hasHost"]
        | Literal["spdx:Core/RelationshipType/hasInput"]
        | Literal["spdx:Core/RelationshipType/hasMetadata"]
        | Literal["spdx:Core/RelationshipType/hasOptionalComponent"]
        | Literal["spdx:Core/RelationshipType/hasOptionalDependency"]
        | Literal["spdx:Core/RelationshipType/hasOutput"]
        | Literal["spdx:Core/RelationshipType/hasPrerequisite"]
        | Literal["spdx:Core/RelationshipType/hasProvidedDependency"]
        | Literal["spdx:Core/RelationshipType/hasRequirement"]
        | Literal["spdx:Core/RelationshipType/hasSpecification"]
        | Literal["spdx:Core/RelationshipType/hasStaticLink"]
        | Literal["spdx:Core/RelationshipType/hasTest"]
        | Literal["spdx:Core/RelationshipType/hasTestCase"]
        | Literal["spdx:Core/RelationshipType/hasVariant"]
        | Literal["spdx:Core/RelationshipType/invokedBy"]
        | Literal["spdx:Core/RelationshipType/modifiedBy"]
        | Literal["spdx:Core/RelationshipType/other"]
        | Literal["spdx:Core/RelationshipType/packagedBy"]
        | Literal["spdx:Core/RelationshipType/patchedBy"]
        | Literal["spdx:Core/RelationshipType/publishedBy"]
        | Literal["spdx:Core/RelationshipType/reportedBy"]
        | Literal["spdx:Core/RelationshipType/republishedBy"]
        | Literal["spdx:Core/RelationshipType/serializedInArtifact"]
        | Literal["spdx:Core/RelationshipType/testedOn"]
        | Literal["spdx:Core/RelationshipType/trainedOn"]
        | Literal["spdx:Core/RelationshipType/underInvestigationFor"]
        | Literal["spdx:Core/RelationshipType/usesTool"]
        | constr(pattern=r"^(?!_:).+:.+")
        | constr(pattern=r"^_:.+")
    )


class SupportType(SupportTypeProps):
    model_config = ConfigDict(
        regex_engine="python-re",
    )
    field_id: constr(pattern=r"^(?!_:).+:.+") | constr(pattern=r"^_:.+") | None = Field(
        None, alias="@id"
    )
    type: Type24


class SupportTypeDerived(
    RootModel[
        SupportType
        | Literal["spdx:Core/SupportType/deployed"]
        | Literal["spdx:Core/SupportType/development"]
        | Literal["spdx:Core/SupportType/endOfSupport"]
        | Literal["spdx:Core/SupportType/limitedSupport"]
        | Literal["spdx:Core/SupportType/noAssertion"]
        | Literal["spdx:Core/SupportType/noSupport"]
        | Literal["spdx:Core/SupportType/support"]
        | str
    ]
):
    model_config = ConfigDict(
        regex_engine="python-re",
    )
    root: (
        SupportType
        | Literal["spdx:Core/SupportType/deployed"]
        | Literal["spdx:Core/SupportType/development"]
        | Literal["spdx:Core/SupportType/endOfSupport"]
        | Literal["spdx:Core/SupportType/limitedSupport"]
        | Literal["spdx:Core/SupportType/noAssertion"]
        | Literal["spdx:Core/SupportType/noSupport"]
        | Literal["spdx:Core/SupportType/support"]
        | constr(pattern=r"^(?!_:).+:.+")
        | constr(pattern=r"^_:.+")
    )


class DatasetConfidentialityLevelType(DatasetConfidentialityLevelTypeProps):
    model_config = ConfigDict(
        regex_engine="python-re",
    )
    field_id: constr(pattern=r"^(?!_:).+:.+") | constr(pattern=r"^_:.+") | None = Field(
        None, alias="@id"
    )
    type: Type26


class DatasetConfidentialityLevelTypeDerived(
    RootModel[
        DatasetConfidentialityLevelType
        | Literal["spdx:Dataset/ConfidentialityLevelType/amber"]
        | Literal["spdx:Dataset/ConfidentialityLevelType/clear"]
        | Literal["spdx:Dataset/ConfidentialityLevelType/green"]
        | Literal["spdx:Dataset/ConfidentialityLevelType/red"]
        | str
    ]
):
    model_config = ConfigDict(
        regex_engine="python-re",
    )
    root: (
        DatasetConfidentialityLevelType
        | Literal["spdx:Dataset/ConfidentialityLevelType/amber"]
        | Literal["spdx:Dataset/ConfidentialityLevelType/clear"]
        | Literal["spdx:Dataset/ConfidentialityLevelType/green"]
        | Literal["spdx:Dataset/ConfidentialityLevelType/red"]
        | constr(pattern=r"^(?!_:).+:.+")
        | constr(pattern=r"^_:.+")
    )


class DatasetDatasetAvailabilityType(DatasetDatasetAvailabilityTypeProps):
    model_config = ConfigDict(
        regex_engine="python-re",
    )
    field_id: constr(pattern=r"^(?!_:).+:.+") | constr(pattern=r"^_:.+") | None = Field(
        None, alias="@id"
    )
    type: Type27


class DatasetDatasetAvailabilityTypeDerived(
    RootModel[
        DatasetDatasetAvailabilityType
        | Literal["spdx:Dataset/DatasetAvailabilityType/clickthrough"]
        | Literal["spdx:Dataset/DatasetAvailabilityType/directDownload"]
        | Literal["spdx:Dataset/DatasetAvailabilityType/query"]
        | Literal["spdx:Dataset/DatasetAvailabilityType/registration"]
        | Literal["spdx:Dataset/DatasetAvailabilityType/scrapingScript"]
        | str
    ]
):
    model_config = ConfigDict(
        regex_engine="python-re",
    )
    root: (
        DatasetDatasetAvailabilityType
        | Literal["spdx:Dataset/DatasetAvailabilityType/clickthrough"]
        | Literal["spdx:Dataset/DatasetAvailabilityType/directDownload"]
        | Literal["spdx:Dataset/DatasetAvailabilityType/query"]
        | Literal["spdx:Dataset/DatasetAvailabilityType/registration"]
        | Literal["spdx:Dataset/DatasetAvailabilityType/scrapingScript"]
        | constr(pattern=r"^(?!_:).+:.+")
        | constr(pattern=r"^_:.+")
    )


class DatasetDatasetType(DatasetDatasetTypeProps):
    model_config = ConfigDict(
        regex_engine="python-re",
    )
    field_id: constr(pattern=r"^(?!_:).+:.+") | constr(pattern=r"^_:.+") | None = Field(
        None, alias="@id"
    )
    type: Type28


class DatasetDatasetTypeDerived(
    RootModel[
        DatasetDatasetType
        | Literal["spdx:Dataset/DatasetType/audio"]
        | Literal["spdx:Dataset/DatasetType/categorical"]
        | Literal["spdx:Dataset/DatasetType/graph"]
        | Literal["spdx:Dataset/DatasetType/image"]
        | Literal["spdx:Dataset/DatasetType/noAssertion"]
        | Literal["spdx:Dataset/DatasetType/numeric"]
        | Literal["spdx:Dataset/DatasetType/other"]
        | Literal["spdx:Dataset/DatasetType/sensor"]
        | Literal["spdx:Dataset/DatasetType/structured"]
        | Literal["spdx:Dataset/DatasetType/syntactic"]
        | Literal["spdx:Dataset/DatasetType/text"]
        | Literal["spdx:Dataset/DatasetType/timeseries"]
        | Literal["spdx:Dataset/DatasetType/timestamp"]
        | Literal["spdx:Dataset/DatasetType/video"]
        | str
    ]
):
    model_config = ConfigDict(
        regex_engine="python-re",
    )
    root: (
        DatasetDatasetType
        | Literal["spdx:Dataset/DatasetType/audio"]
        | Literal["spdx:Dataset/DatasetType/categorical"]
        | Literal["spdx:Dataset/DatasetType/graph"]
        | Literal["spdx:Dataset/DatasetType/image"]
        | Literal["spdx:Dataset/DatasetType/noAssertion"]
        | Literal["spdx:Dataset/DatasetType/numeric"]
        | Literal["spdx:Dataset/DatasetType/other"]
        | Literal["spdx:Dataset/DatasetType/sensor"]
        | Literal["spdx:Dataset/DatasetType/structured"]
        | Literal["spdx:Dataset/DatasetType/syntactic"]
        | Literal["spdx:Dataset/DatasetType/text"]
        | Literal["spdx:Dataset/DatasetType/timeseries"]
        | Literal["spdx:Dataset/DatasetType/timestamp"]
        | Literal["spdx:Dataset/DatasetType/video"]
        | constr(pattern=r"^(?!_:).+:.+")
        | constr(pattern=r"^_:.+")
    )


class ExtensionCdxPropertyEntry(ExtensionCdxPropertyEntryProps):
    model_config = ConfigDict(
        regex_engine="python-re",
    )
    field_id: constr(pattern=r"^(?!_:).+:.+") | constr(pattern=r"^_:.+") | None = Field(
        None, alias="@id"
    )
    type: Type30


class ExtensionExtension(ExtensionExtensionProps):
    model_config = ConfigDict(
        regex_engine="python-re",
    )
    field_id: constr(pattern=r"^(?!_:).+:.+") | constr(pattern=r"^_:.+") | None = Field(
        None, alias="@id"
    )
    type: constr(pattern=r"^(?!_:).+:.+")


class SecurityCvssSeverityType(SecurityCvssSeverityTypeProps):
    model_config = ConfigDict(
        regex_engine="python-re",
    )
    field_id: constr(pattern=r"^(?!_:).+:.+") | constr(pattern=r"^_:.+") | None = Field(
        None, alias="@id"
    )
    type: Type31


class SecurityCvssSeverityTypeDerived(
    RootModel[
        SecurityCvssSeverityType
        | Literal["spdx:Security/CvssSeverityType/critical"]
        | Literal["spdx:Security/CvssSeverityType/high"]
        | Literal["spdx:Security/CvssSeverityType/low"]
        | Literal["spdx:Security/CvssSeverityType/medium"]
        | Literal["spdx:Security/CvssSeverityType/none"]
        | str
    ]
):
    model_config = ConfigDict(
        regex_engine="python-re",
    )
    root: (
        SecurityCvssSeverityType
        | Literal["spdx:Security/CvssSeverityType/critical"]
        | Literal["spdx:Security/CvssSeverityType/high"]
        | Literal["spdx:Security/CvssSeverityType/low"]
        | Literal["spdx:Security/CvssSeverityType/medium"]
        | Literal["spdx:Security/CvssSeverityType/none"]
        | constr(pattern=r"^(?!_:).+:.+")
        | constr(pattern=r"^_:.+")
    )


class SecurityExploitCatalogType(SecurityExploitCatalogTypeProps):
    model_config = ConfigDict(
        regex_engine="python-re",
    )
    field_id: constr(pattern=r"^(?!_:).+:.+") | constr(pattern=r"^_:.+") | None = Field(
        None, alias="@id"
    )
    type: Type32


class SecurityExploitCatalogTypeDerived(
    RootModel[
        SecurityExploitCatalogType
        | Literal["spdx:Security/ExploitCatalogType/kev"]
        | Literal["spdx:Security/ExploitCatalogType/other"]
        | str
    ]
):
    model_config = ConfigDict(
        regex_engine="python-re",
    )
    root: (
        SecurityExploitCatalogType
        | Literal["spdx:Security/ExploitCatalogType/kev"]
        | Literal["spdx:Security/ExploitCatalogType/other"]
        | constr(pattern=r"^(?!_:).+:.+")
        | constr(pattern=r"^_:.+")
    )


class SecuritySsvcDecisionType(SecuritySsvcDecisionTypeProps):
    model_config = ConfigDict(
        regex_engine="python-re",
    )
    field_id: constr(pattern=r"^(?!_:).+:.+") | constr(pattern=r"^_:.+") | None = Field(
        None, alias="@id"
    )
    type: Type33


class SecuritySsvcDecisionTypeDerived(
    RootModel[
        SecuritySsvcDecisionType
        | Literal["spdx:Security/SsvcDecisionType/act"]
        | Literal["spdx:Security/SsvcDecisionType/attend"]
        | Literal["spdx:Security/SsvcDecisionType/track"]
        | Literal["spdx:Security/SsvcDecisionType/trackStar"]
        | str
    ]
):
    model_config = ConfigDict(
        regex_engine="python-re",
    )
    root: (
        SecuritySsvcDecisionType
        | Literal["spdx:Security/SsvcDecisionType/act"]
        | Literal["spdx:Security/SsvcDecisionType/attend"]
        | Literal["spdx:Security/SsvcDecisionType/track"]
        | Literal["spdx:Security/SsvcDecisionType/trackStar"]
        | constr(pattern=r"^(?!_:).+:.+")
        | constr(pattern=r"^_:.+")
    )


class SecurityVexJustificationType(SecurityVexJustificationTypeProps):
    model_config = ConfigDict(
        regex_engine="python-re",
    )
    field_id: constr(pattern=r"^(?!_:).+:.+") | constr(pattern=r"^_:.+") | None = Field(
        None, alias="@id"
    )
    type: Type34


class SecurityVexJustificationTypeDerived(
    RootModel[
        SecurityVexJustificationType
        | Literal["spdx:Security/VexJustificationType/componentNotPresent"]
        | Literal["spdx:Security/VexJustificationType/inlineMitigationsAlreadyExist"]
        | Literal["spdx:Security/VexJustificationType/vulnerableCodeCannotBeControlledByAdversary"]
        | Literal["spdx:Security/VexJustificationType/vulnerableCodeNotInExecutePath"]
        | Literal["spdx:Security/VexJustificationType/vulnerableCodeNotPresent"]
        | str
    ]
):
    model_config = ConfigDict(
        regex_engine="python-re",
    )
    root: (
        SecurityVexJustificationType
        | Literal["spdx:Security/VexJustificationType/componentNotPresent"]
        | Literal["spdx:Security/VexJustificationType/inlineMitigationsAlreadyExist"]
        | Literal["spdx:Security/VexJustificationType/vulnerableCodeCannotBeControlledByAdversary"]
        | Literal["spdx:Security/VexJustificationType/vulnerableCodeNotInExecutePath"]
        | Literal["spdx:Security/VexJustificationType/vulnerableCodeNotPresent"]
        | constr(pattern=r"^(?!_:).+:.+")
        | constr(pattern=r"^_:.+")
    )


class SoftwareContentIdentifierProps(IntegrityMethodProps):
    software_contentIdentifierType: PropSoftwareContentIdentifierSoftwareContentIdentifierType
    software_contentIdentifierValue: str


class SoftwareContentIdentifierType(SoftwareContentIdentifierTypeProps):
    model_config = ConfigDict(
        regex_engine="python-re",
    )
    field_id: constr(pattern=r"^(?!_:).+:.+") | constr(pattern=r"^_:.+") | None = Field(
        None, alias="@id"
    )
    type: Type38


class SoftwareContentIdentifierTypeDerived(
    RootModel[
        SoftwareContentIdentifierType
        | Literal["spdx:Software/ContentIdentifierType/gitoid"]
        | Literal["spdx:Software/ContentIdentifierType/swhid"]
        | str
    ]
):
    model_config = ConfigDict(
        regex_engine="python-re",
    )
    root: (
        SoftwareContentIdentifierType
        | Literal["spdx:Software/ContentIdentifierType/gitoid"]
        | Literal["spdx:Software/ContentIdentifierType/swhid"]
        | constr(pattern=r"^(?!_:).+:.+")
        | constr(pattern=r"^_:.+")
    )


class SoftwareFileKindType(SoftwareFileKindTypeProps):
    model_config = ConfigDict(
        regex_engine="python-re",
    )
    field_id: constr(pattern=r"^(?!_:).+:.+") | constr(pattern=r"^_:.+") | None = Field(
        None, alias="@id"
    )
    type: Type39


class SoftwareFileKindTypeDerived(
    RootModel[
        SoftwareFileKindType
        | Literal["spdx:Software/FileKindType/directory"]
        | Literal["spdx:Software/FileKindType/file"]
        | str
    ]
):
    model_config = ConfigDict(
        regex_engine="python-re",
    )
    root: (
        SoftwareFileKindType
        | Literal["spdx:Software/FileKindType/directory"]
        | Literal["spdx:Software/FileKindType/file"]
        | constr(pattern=r"^(?!_:).+:.+")
        | constr(pattern=r"^_:.+")
    )


class SoftwareSbomType(SoftwareSbomTypeProps):
    model_config = ConfigDict(
        regex_engine="python-re",
    )
    field_id: constr(pattern=r"^(?!_:).+:.+") | constr(pattern=r"^_:.+") | None = Field(
        None, alias="@id"
    )
    type: Type40


class SoftwareSbomTypeDerived(
    RootModel[
        SoftwareSbomType
        | Literal["spdx:Software/SbomType/analyzed"]
        | Literal["spdx:Software/SbomType/build"]
        | Literal["spdx:Software/SbomType/deployed"]
        | Literal["spdx:Software/SbomType/design"]
        | Literal["spdx:Software/SbomType/runtime"]
        | Literal["spdx:Software/SbomType/source"]
        | str
    ]
):
    model_config = ConfigDict(
        regex_engine="python-re",
    )
    root: (
        SoftwareSbomType
        | Literal["spdx:Software/SbomType/analyzed"]
        | Literal["spdx:Software/SbomType/build"]
        | Literal["spdx:Software/SbomType/deployed"]
        | Literal["spdx:Software/SbomType/design"]
        | Literal["spdx:Software/SbomType/runtime"]
        | Literal["spdx:Software/SbomType/source"]
        | constr(pattern=r"^(?!_:).+:.+")
        | constr(pattern=r"^_:.+")
    )


class SoftwareSoftwarePurpose(SoftwareSoftwarePurposeProps):
    model_config = ConfigDict(
        regex_engine="python-re",
    )
    field_id: constr(pattern=r"^(?!_:).+:.+") | constr(pattern=r"^_:.+") | None = Field(
        None, alias="@id"
    )
    type: Type41


class SoftwareSoftwarePurposeDerived(
    RootModel[
        SoftwareSoftwarePurpose
        | Literal["spdx:Software/SoftwarePurpose/application"]
        | Literal["spdx:Software/SoftwarePurpose/archive"]
        | Literal["spdx:Software/SoftwarePurpose/bom"]
        | Literal["spdx:Software/SoftwarePurpose/configuration"]
        | Literal["spdx:Software/SoftwarePurpose/container"]
        | Literal["spdx:Software/SoftwarePurpose/data"]
        | Literal["spdx:Software/SoftwarePurpose/device"]
        | Literal["spdx:Software/SoftwarePurpose/deviceDriver"]
        | Literal["spdx:Software/SoftwarePurpose/diskImage"]
        | Literal["spdx:Software/SoftwarePurpose/documentation"]
        | Literal["spdx:Software/SoftwarePurpose/evidence"]
        | Literal["spdx:Software/SoftwarePurpose/executable"]
        | Literal["spdx:Software/SoftwarePurpose/file"]
        | Literal["spdx:Software/SoftwarePurpose/filesystemImage"]
        | Literal["spdx:Software/SoftwarePurpose/firmware"]
        | Literal["spdx:Software/SoftwarePurpose/framework"]
        | Literal["spdx:Software/SoftwarePurpose/install"]
        | Literal["spdx:Software/SoftwarePurpose/library"]
        | Literal["spdx:Software/SoftwarePurpose/manifest"]
        | Literal["spdx:Software/SoftwarePurpose/model"]
        | Literal["spdx:Software/SoftwarePurpose/module"]
        | Literal["spdx:Software/SoftwarePurpose/operatingSystem"]
        | Literal["spdx:Software/SoftwarePurpose/other"]
        | Literal["spdx:Software/SoftwarePurpose/patch"]
        | Literal["spdx:Software/SoftwarePurpose/platform"]
        | Literal["spdx:Software/SoftwarePurpose/requirement"]
        | Literal["spdx:Software/SoftwarePurpose/source"]
        | Literal["spdx:Software/SoftwarePurpose/specification"]
        | Literal["spdx:Software/SoftwarePurpose/test"]
        | str
    ]
):
    model_config = ConfigDict(
        regex_engine="python-re",
    )
    root: (
        SoftwareSoftwarePurpose
        | Literal["spdx:Software/SoftwarePurpose/application"]
        | Literal["spdx:Software/SoftwarePurpose/archive"]
        | Literal["spdx:Software/SoftwarePurpose/bom"]
        | Literal["spdx:Software/SoftwarePurpose/configuration"]
        | Literal["spdx:Software/SoftwarePurpose/container"]
        | Literal["spdx:Software/SoftwarePurpose/data"]
        | Literal["spdx:Software/SoftwarePurpose/device"]
        | Literal["spdx:Software/SoftwarePurpose/deviceDriver"]
        | Literal["spdx:Software/SoftwarePurpose/diskImage"]
        | Literal["spdx:Software/SoftwarePurpose/documentation"]
        | Literal["spdx:Software/SoftwarePurpose/evidence"]
        | Literal["spdx:Software/SoftwarePurpose/executable"]
        | Literal["spdx:Software/SoftwarePurpose/file"]
        | Literal["spdx:Software/SoftwarePurpose/filesystemImage"]
        | Literal["spdx:Software/SoftwarePurpose/firmware"]
        | Literal["spdx:Software/SoftwarePurpose/framework"]
        | Literal["spdx:Software/SoftwarePurpose/install"]
        | Literal["spdx:Software/SoftwarePurpose/library"]
        | Literal["spdx:Software/SoftwarePurpose/manifest"]
        | Literal["spdx:Software/SoftwarePurpose/model"]
        | Literal["spdx:Software/SoftwarePurpose/module"]
        | Literal["spdx:Software/SoftwarePurpose/operatingSystem"]
        | Literal["spdx:Software/SoftwarePurpose/other"]
        | Literal["spdx:Software/SoftwarePurpose/patch"]
        | Literal["spdx:Software/SoftwarePurpose/platform"]
        | Literal["spdx:Software/SoftwarePurpose/requirement"]
        | Literal["spdx:Software/SoftwarePurpose/source"]
        | Literal["spdx:Software/SoftwarePurpose/specification"]
        | Literal["spdx:Software/SoftwarePurpose/test"]
        | constr(pattern=r"^(?!_:).+:.+")
        | constr(pattern=r"^_:.+")
    )


class Hash(HashProps):
    model_config = ConfigDict(
        regex_engine="python-re",
    )
    field_id: constr(pattern=r"^(?!_:).+:.+") | constr(pattern=r"^_:.+") | None = Field(
        None, alias="@id"
    )
    type: Type46


class ExternalIdentifier(ExternalIdentifierProps):
    model_config = ConfigDict(
        regex_engine="python-re",
    )
    field_id: constr(pattern=r"^(?!_:).+:.+") | constr(pattern=r"^_:.+") | None = Field(
        None, alias="@id"
    )
    type: Type7


class NamespaceMap(NamespaceMapProps):
    model_config = ConfigDict(
        regex_engine="python-re",
    )
    field_id: constr(pattern=r"^(?!_:).+:.+") | constr(pattern=r"^_:.+") | None = Field(
        None, alias="@id"
    )
    type: Type15


class SoftwareContentIdentifier(SoftwareContentIdentifierProps):
    model_config = ConfigDict(
        regex_engine="python-re",
    )
    field_id: constr(pattern=r"^(?!_:).+:.+") | constr(pattern=r"^_:.+") | None = Field(
        None, alias="@id"
    )
    type: Type37


ExtensionCdxProperty = TypeAliasType(
    "ExtensionCdxProperty",
    Annotated[
        list[
            ExtensionCdxPropertyEntry
            | Annotated[str, Field(pattern=compile("^(?!_:).+:.+"))]
            | Annotated[str, Field(pattern=r"^_:.+")]
        ],
        Field(min_length=1),
    ],
)


class ExtensionCdxPropertiesExtensionProps(ExtensionExtensionProps):
    extension_cdxProperty: ExtensionCdxProperty


class AiEnergyConsumptionProps(SHACLClass):
    model_config = ConfigDict(
        regex_engine="python-re",
    )
    ai_finetuningEnergyConsumption: (
        list[
            AiEnergyConsumptionDescription
            | constr(pattern=r"^(?!_:).+:.+")
            | constr(pattern=r"^_:.+")
        ]
        | None
    ) = None
    ai_inferenceEnergyConsumption: (
        list[
            AiEnergyConsumptionDescription
            | constr(pattern=r"^(?!_:).+:.+")
            | constr(pattern=r"^_:.+")
        ]
        | None
    ) = None
    ai_trainingEnergyConsumption: (
        list[
            AiEnergyConsumptionDescription
            | constr(pattern=r"^(?!_:).+:.+")
            | constr(pattern=r"^_:.+")
        ]
        | None
    ) = None


class ExtensionCdxPropertiesExtension(ExtensionCdxPropertiesExtensionProps):
    model_config = ConfigDict(
        regex_engine="python-re",
    )
    field_id: constr(pattern=r"^(?!_:).+:.+") | constr(pattern=r"^_:.+") | None = Field(
        None, alias="@id"
    )
    type: Type58


class ExtensionCdxPropertiesExtensionDerived(RootModel[ExtensionCdxPropertiesExtension | str]):
    model_config = ConfigDict(
        regex_engine="python-re",
    )
    root: (
        ExtensionCdxPropertiesExtension | constr(pattern=r"^(?!_:).+:.+") | constr(pattern=r"^_:.+")
    )


class AiEnergyConsumption(AiEnergyConsumptionProps):
    model_config = ConfigDict(
        regex_engine="python-re",
    )
    field_id: constr(pattern=r"^(?!_:).+:.+") | constr(pattern=r"^_:.+") | None = Field(
        None, alias="@id"
    )
    type: Type


class Document1(BaseModel):
    model_config = ConfigDict(
        extra="forbid",
    )
    field_context: Literal["https://spdx.org/rdf/3.0.1/spdx-context.jsonld"] = Field(
        ..., alias="@context"
    )
    field_graph: list[
        AiEnergyConsumption
        | AiEnergyConsumptionDescription
        | AiEnergyUnitType
        | AiSafetyRiskAssessmentType
        | AnnotationType
        | CreationInfo
        | DictionaryEntry
        | ExternalIdentifier
        | ExternalIdentifierType
        | ExternalMap
        | ExternalRef
        | ExternalRefType
        | HashAlgorithm
        | IndividualElement
        | LifecycleScopeType
        | NamespaceMap
        | PackageVerificationCode
        | PositiveIntegerRange
        | PresenceType
        | ProfileIdentifierType
        | Relationship
        | RelationshipCompleteness
        | RelationshipType
        | SpdxDocument
        | SupportType
        | Tool
        | DatasetConfidentialityLevelType
        | DatasetDatasetAvailabilityType
        | DatasetDatasetType
        | ExpandedlicensingListedLicenseException
        | ExtensionCdxPropertyEntry
        | SecurityCvssSeverityType
        | SecurityExploitCatalogType
        | SecuritySsvcDecisionType
        | SecurityVexJustificationType
        | SimplelicensingLicenseExpression
        | SimplelicensingSimpleLicensingText
        | SoftwareContentIdentifier
        | SoftwareContentIdentifierType
        | SoftwareFileKindType
        | SoftwareSbomType
        | SoftwareSoftwarePurpose
        | BuildBuild
        | Agent
        | Annotation
        | Bundle
        | Hash
        | LifecycleScopedRelationship
        | Organization
        | Person
        | SoftwareAgent
        | ExpandedlicensingConjunctiveLicenseSet
        | ExpandedlicensingCustomLicenseAddition
        | ExpandedlicensingDisjunctiveLicenseSet
        | ExpandedlicensingIndividualLicensingInfo
        | ExpandedlicensingListedLicense
        | ExpandedlicensingOrLaterOperator
        | ExpandedlicensingWithAdditionOperator
        | ExtensionCdxPropertiesExtension
        | SecurityCvssV2VulnAssessmentRelationship
        | SecurityCvssV3VulnAssessmentRelationship
        | SecurityCvssV4VulnAssessmentRelationship
        | SecurityEpssVulnAssessmentRelationship
        | SecurityExploitCatalogVulnAssessmentRelationship
        | SecuritySsvcVulnAssessmentRelationship
        | SecurityVulnerability
        | Bom
        | ExpandedlicensingCustomLicense
        | SecurityVexAffectedVulnAssessmentRelationship
        | SecurityVexFixedVulnAssessmentRelationship
        | SecurityVexNotAffectedVulnAssessmentRelationship
        | SecurityVexUnderInvestigationVulnAssessmentRelationship
        | SoftwareFile
        | SoftwarePackage
        | SoftwareSbom
        | SoftwareSnippet
        | AiAIPackage
        | DatasetDatasetPackage
    ] = Field(..., alias="@graph", description="Top level container for JSON-LD objects")


CreatedBy = TypeAliasType(
    "CreatedBy", Annotated[list["PropCreationInfoCreatedBy"], Field(min_length=1)]
)


class CreationInfoProps(SHACLClass):
    comment: str | None = None
    created: PropCreationInfoCreated
    createdBy: CreatedBy
    createdUsing: list[PropCreationInfoCreatedUsing] | None = None
    specVersion: constr(
        pattern=r"^(0|[1-9]\d*)\.(0|[1-9]\d*)\.(0|[1-9]\d*)(?:-((?:0|[1-9]\d*|\d*[a-zA-Z-][0-9a-zA-Z-]*)(?:\.(?:0|[1-9]\d*|\d*[a-zA-Z-][0-9a-zA-Z-]*))*))?(?:\+([0-9a-zA-Z-]+(?:\.[0-9a-zA-Z-]+)*))?$"
    )


class ElementProps(SHACLClass):
    model_config = ConfigDict(
        regex_engine="python-re",
    )
    comment: str | None = None
    creationInfo: PropElementCreationInfo
    description: str | None = None
    extension: (
        list[
            ExtensionCdxPropertiesExtension
            | ExtensionExtensionProps
            | constr(pattern=r"^(?!_:).+:.+")
            | constr(pattern=r"^_:.+")
        ]
        | None
    ) = None
    externalIdentifier: (
        list[ExternalIdentifier | constr(pattern=r"^(?!_:).+:.+") | constr(pattern=r"^_:.+")] | None
    ) = None
    externalRef: (
        list[ExternalRef | constr(pattern=r"^(?!_:).+:.+") | constr(pattern=r"^_:.+")] | None
    ) = None
    name: str | None = None
    summary: str | None = None
    verifiedUsing: (
        list[
            Hash
            | PackageVerificationCode
            | SoftwareContentIdentifier
            | constr(pattern=r"^(?!_:).+:.+")
            | constr(pattern=r"^_:.+")
        ]
        | None
    ) = None


class ExternalMapProps(SHACLClass):
    model_config = ConfigDict(
        regex_engine="python-re",
    )
    definingArtifact: PropExternalMapDefiningArtifact | None = None
    externalSpdxId: str
    locationHint: str | None = None
    verifiedUsing: (
        list[
            Hash
            | PackageVerificationCode
            | SoftwareContentIdentifier
            | constr(pattern=r"^(?!_:).+:.+")
            | constr(pattern=r"^_:.+")
        ]
        | None
    ) = None


To = TypeAliasType("To", Annotated[list["PropRelationshipTo"], Field(min_length=1)])


ExpandedlicensingMember = TypeAliasType(
    "ExpandedlicensingMember",
    Annotated[
        list["PropExpandedlicensingConjunctiveLicenseSetExpandedlicensingMember"],
        Field(min_length=2),
    ],
)


ExpandedlicensingMember1 = TypeAliasType(
    "ExpandedlicensingMember1",
    Annotated[
        list["PropExpandedlicensingDisjunctiveLicenseSetExpandedlicensingMember"],
        Field(min_length=2),
    ],
)


class CreationInfo(CreationInfoProps):
    model_config = ConfigDict(
        regex_engine="python-re",
    )
    field_id: constr(pattern=r"^(?!_:).+:.+") | constr(pattern=r"^_:.+") | None = Field(
        None, alias="@id"
    )
    type: Type5


class ElementCollectionProps(ElementProps):
    element: list[PropElementCollectionElement] | None = None
    profileConformance: list[PropElementCollectionProfileConformance] | None = None
    rootElement: list[PropElementCollectionRootElement] | None = None


class IndividualElementProps(ElementProps):
    pass


class RelationshipProps(ElementProps):
    completeness: PropRelationshipCompleteness | None = None
    endTime: PropRelationshipEndTime | None = None
    from_: PropRelationshipFrom = Field(..., alias="from")
    relationshipType: PropRelationshipRelationshipType
    startTime: PropRelationshipStartTime | None = None
    to: To


class ToolProps(IndividualElementProps):
    pass


class ExpandedlicensingLicenseAdditionProps(ElementProps):
    expandedlicensing_additionText: str
    expandedlicensing_isDeprecatedAdditionId: bool | None = None
    expandedlicensing_licenseXml: str | None = None
    expandedlicensing_obsoletedBy: str | None = None
    expandedlicensing_seeAlso: list[str] | None = None
    expandedlicensing_standardAdditionTemplate: str | None = None


class SimplelicensingAnyLicenseInfoProps(IndividualElementProps):
    pass


class SimplelicensingSimpleLicensingTextProps(ElementProps):
    simplelicensing_licenseText: str


class BuildBuildProps(ElementProps):
    model_config = ConfigDict(
        regex_engine="python-re",
    )
    build_buildEndTime: PropBuildBuildBuildBuildEndTime | None = None
    build_buildId: str | None = None
    build_buildStartTime: PropBuildBuildBuildBuildStartTime | None = None
    build_buildType: str
    build_configSourceDigest: (
        list[Hash | constr(pattern=r"^(?!_:).+:.+") | constr(pattern=r"^_:.+")] | None
    ) = None
    build_configSourceEntrypoint: list[str] | None = None
    build_configSourceUri: list[str] | None = None
    build_environment: (
        list[DictionaryEntry | constr(pattern=r"^(?!_:).+:.+") | constr(pattern=r"^_:.+")] | None
    ) = None
    build_parameter: (
        list[DictionaryEntry | constr(pattern=r"^(?!_:).+:.+") | constr(pattern=r"^_:.+")] | None
    ) = None


class AgentProps(IndividualElementProps):
    pass


class AnnotationProps(ElementProps):
    annotationType: PropAnnotationAnnotationType
    contentType: constr(pattern=r"^[^\/]+\/[^\/]+$") | None = None
    statement: str | None = None
    subject: PropAnnotationSubject


class ArtifactProps(ElementProps):
    builtTime: PropArtifactBuiltTime | None = None
    originatedBy: list[PropArtifactOriginatedBy] | None = None
    releaseTime: PropArtifactReleaseTime | None = None
    standardName: list[str] | None = None
    suppliedBy: PropArtifactSuppliedBy | None = None
    supportLevel: list[PropArtifactSupportLevel] | None = None
    validUntilTime: PropArtifactValidUntilTime | None = None


class ExternalMap(ExternalMapProps):
    model_config = ConfigDict(
        regex_engine="python-re",
    )
    field_id: constr(pattern=r"^(?!_:).+:.+") | constr(pattern=r"^_:.+") | None = Field(
        None, alias="@id"
    )
    type: Type9


class SpdxDocumentProps(ElementCollectionProps):
    model_config = ConfigDict(
        regex_engine="python-re",
    )
    dataLicense: PropSpdxDocumentDataLicense | None = None
    import_: list[PropSpdxDocumentImport] | None = Field(None, alias="import")
    namespaceMap: (
        list[NamespaceMap | constr(pattern=r"^(?!_:).+:.+") | constr(pattern=r"^_:.+")] | None
    ) = None


class BundleProps(ElementCollectionProps):
    context: str | None = None


class IndividualElement(IndividualElementProps):
    model_config = ConfigDict(
        regex_engine="python-re",
    )
    spdxId: constr(pattern=r"^(?!_:).+:.+")
    type: Type13


class Relationship(RelationshipProps):
    model_config = ConfigDict(
        regex_engine="python-re",
    )
    spdxId: constr(pattern=r"^(?!_:).+:.+")
    type: Type20


class SecurityVulnAssessmentRelationshipProps(RelationshipProps):
    suppliedBy: PropSecurityVulnAssessmentRelationshipSuppliedBy | None = None
    security_assessedElement: (
        PropSecurityVulnAssessmentRelationshipSecurityAssessedElement | None
    ) = None
    security_modifiedTime: PropSecurityVulnAssessmentRelationshipSecurityModifiedTime | None = None
    security_publishedTime: PropSecurityVulnAssessmentRelationshipSecurityPublishedTime | None = (
        None
    )
    security_withdrawnTime: PropSecurityVulnAssessmentRelationshipSecurityWithdrawnTime | None = (
        None
    )


class LifecycleScopedRelationshipProps(RelationshipProps):
    scope: PropLifecycleScopedRelationshipScope | None = None


class Tool(ToolProps):
    model_config = ConfigDict(
        regex_engine="python-re",
    )
    spdxId: constr(pattern=r"^(?!_:).+:.+")
    type: Type25


class ExpandedlicensingListedLicenseExceptionProps(ExpandedlicensingLicenseAdditionProps):
    expandedlicensing_deprecatedVersion: str | None = None
    expandedlicensing_listVersionAdded: str | None = None


class ExpandedlicensingCustomLicenseAdditionProps(ExpandedlicensingLicenseAdditionProps):
    pass


class SimplelicensingLicenseExpressionProps(SimplelicensingAnyLicenseInfoProps):
    model_config = ConfigDict(
        regex_engine="python-re",
    )
    simplelicensing_customIdToUri: (
        list[DictionaryEntry | constr(pattern=r"^(?!_:).+:.+") | constr(pattern=r"^_:.+")] | None
    ) = None
    simplelicensing_licenseExpression: str
    simplelicensing_licenseListVersion: (
        constr(
            pattern=r"^(0|[1-9]\d*)\.(0|[1-9]\d*)\.(0|[1-9]\d*)(?:-((?:0|[1-9]\d*|\d*[a-zA-Z-][0-9a-zA-Z-]*)(?:\.(?:0|[1-9]\d*|\d*[a-zA-Z-][0-9a-zA-Z-]*))*))?(?:\+([0-9a-zA-Z-]+(?:\.[0-9a-zA-Z-]+)*))?$"
        )
        | None
    ) = None


class ExpandedlicensingConjunctiveLicenseSetProps(SimplelicensingAnyLicenseInfoProps):
    expandedlicensing_member: ExpandedlicensingMember


class ExpandedlicensingDisjunctiveLicenseSetProps(SimplelicensingAnyLicenseInfoProps):
    expandedlicensing_member: ExpandedlicensingMember1


class ExpandedlicensingExtendableLicenseProps(SimplelicensingAnyLicenseInfoProps):
    pass


class ExpandedlicensingIndividualLicensingInfoProps(ExpandedlicensingExtendableLicenseProps):
    pass


class ExpandedlicensingWithAdditionOperatorProps(SimplelicensingAnyLicenseInfoProps):
    expandedlicensing_subjectAddition: (
        PropExpandedlicensingWithAdditionOperatorExpandedlicensingSubjectAddition
    )
    expandedlicensing_subjectExtendableLicense: (
        PropExpandedlicensingWithAdditionOperatorExpandedlicensingSubjectExtendableLicense
    )


class SimplelicensingSimpleLicensingText(SimplelicensingSimpleLicensingTextProps):
    model_config = ConfigDict(
        regex_engine="python-re",
    )
    spdxId: constr(pattern=r"^(?!_:).+:.+")
    type: Type36


class BuildBuild(BuildBuildProps):
    model_config = ConfigDict(
        regex_engine="python-re",
    )
    spdxId: constr(pattern=r"^(?!_:).+:.+")
    type: Type42


class Agent(AgentProps):
    model_config = ConfigDict(
        regex_engine="python-re",
    )
    spdxId: constr(pattern=r"^(?!_:).+:.+")
    type: Type43


class OrganizationProps(AgentProps):
    pass


class PersonProps(OrganizationProps):
    pass


class SoftwareAgentProps(OrganizationProps):
    pass


class Annotation(AnnotationProps):
    model_config = ConfigDict(
        regex_engine="python-re",
    )
    spdxId: constr(pattern=r"^(?!_:).+:.+")
    type: Type44


class SecurityVulnerabilityProps(ArtifactProps):
    security_modifiedTime: PropSecurityVulnerabilitySecurityModifiedTime | None = None
    security_publishedTime: PropSecurityVulnerabilitySecurityPublishedTime | None = None
    security_withdrawnTime: PropSecurityVulnerabilitySecurityWithdrawnTime | None = None


class SoftwareSoftwareArtifactProps(ArtifactProps):
    model_config = ConfigDict(
        regex_engine="python-re",
    )
    software_additionalPurpose: (
        list[PropSoftwareSoftwareArtifactSoftwareAdditionalPurpose] | None
    ) = None
    software_attributionText: list[str] | None = None
    software_contentIdentifier: (
        list[SoftwareContentIdentifier | constr(pattern=r"^(?!_:).+:.+") | constr(pattern=r"^_:.+")]
        | None
    ) = None
    software_copyrightText: str | None = None
    software_primaryPurpose: PropSoftwareSoftwareArtifactSoftwareAdditionalPurpose | None = None


class PropElementCreationInfo(RootModel[CreationInfo | str]):
    model_config = ConfigDict(
        regex_engine="python-re",
    )
    root: CreationInfo | constr(pattern=r"^(?!_:).+:.+") | constr(pattern=r"^_:.+")


class SpdxDocument(SpdxDocumentProps):
    model_config = ConfigDict(
        regex_engine="python-re",
    )
    spdxId: constr(pattern=r"^(?!_:).+:.+")
    type: Type23


class Bundle(BundleProps):
    model_config = ConfigDict(
        regex_engine="python-re",
    )
    spdxId: constr(pattern=r"^(?!_:).+:.+")
    type: Type45


class BomProps(BundleProps):
    pass


class IndividualElementDerived(
    RootModel[IndividualElement | Literal["NoAssertionElement"] | Literal["NoneElement"] | str]
):
    model_config = ConfigDict(
        regex_engine="python-re",
    )
    root: (
        IndividualElement
        | Literal["NoAssertionElement"]
        | Literal["NoneElement"]
        | constr(pattern=r"^(?!_:).+:.+")
        | constr(pattern=r"^_:.+")
    )


class SecurityCvssV2VulnAssessmentRelationshipProps(SecurityVulnAssessmentRelationshipProps):
    security_score: float | constr(pattern=r"^-?[0-9]+(\.[0-9]*)?$")
    security_vectorString: str


class SecurityCvssV3VulnAssessmentRelationshipProps(SecurityVulnAssessmentRelationshipProps):
    security_score: float | constr(pattern=r"^-?[0-9]+(\.[0-9]*)?$")
    security_severity: PropSecurityCvssV3VulnAssessmentRelationshipSecuritySeverity
    security_vectorString: str


class SecurityCvssV4VulnAssessmentRelationshipProps(SecurityVulnAssessmentRelationshipProps):
    security_score: float | constr(pattern=r"^-?[0-9]+(\.[0-9]*)?$")
    security_severity: PropSecurityCvssV3VulnAssessmentRelationshipSecuritySeverity
    security_vectorString: str


class SecurityEpssVulnAssessmentRelationshipProps(SecurityVulnAssessmentRelationshipProps):
    security_percentile: float | constr(pattern=r"^-?[0-9]+(\.[0-9]*)?$")
    security_probability: float | constr(pattern=r"^-?[0-9]+(\.[0-9]*)?$")


class SecurityExploitCatalogVulnAssessmentRelationshipProps(
    SecurityVulnAssessmentRelationshipProps
):
    security_catalogType: PropSecurityExploitCatalogVulnAssessmentRelationshipSecurityCatalogType
    security_exploited: bool
    security_locator: str


class SecuritySsvcVulnAssessmentRelationshipProps(SecurityVulnAssessmentRelationshipProps):
    security_decisionType: PropSecuritySsvcVulnAssessmentRelationshipSecurityDecisionType


class SecurityVexVulnAssessmentRelationshipProps(SecurityVulnAssessmentRelationshipProps):
    security_statusNotes: str | None = None
    security_vexVersion: str | None = None


class LifecycleScopedRelationship(LifecycleScopedRelationshipProps):
    model_config = ConfigDict(
        regex_engine="python-re",
    )
    spdxId: constr(pattern=r"^(?!_:).+:.+")
    type: Type47


class ExpandedlicensingListedLicenseException(ExpandedlicensingListedLicenseExceptionProps):
    model_config = ConfigDict(
        regex_engine="python-re",
    )
    spdxId: constr(pattern=r"^(?!_:).+:.+")
    type: Type29


class ExpandedlicensingCustomLicenseAddition(ExpandedlicensingCustomLicenseAdditionProps):
    model_config = ConfigDict(
        regex_engine="python-re",
    )
    spdxId: constr(pattern=r"^(?!_:).+:.+")
    type: Type52


class SimplelicensingLicenseExpression(SimplelicensingLicenseExpressionProps):
    model_config = ConfigDict(
        regex_engine="python-re",
    )
    spdxId: constr(pattern=r"^(?!_:).+:.+")
    type: Type35


class ExpandedlicensingConjunctiveLicenseSet(ExpandedlicensingConjunctiveLicenseSetProps):
    model_config = ConfigDict(
        regex_engine="python-re",
    )
    spdxId: constr(pattern=r"^(?!_:).+:.+")
    type: Type51


class ExpandedlicensingDisjunctiveLicenseSet(ExpandedlicensingDisjunctiveLicenseSetProps):
    model_config = ConfigDict(
        regex_engine="python-re",
    )
    spdxId: constr(pattern=r"^(?!_:).+:.+")
    type: Type53


class ExpandedlicensingLicenseProps(ExpandedlicensingExtendableLicenseProps):
    expandedlicensing_isDeprecatedLicenseId: bool | None = None
    expandedlicensing_isFsfLibre: bool | None = None
    expandedlicensing_isOsiApproved: bool | None = None
    expandedlicensing_licenseXml: str | None = None
    expandedlicensing_obsoletedBy: str | None = None
    expandedlicensing_seeAlso: list[str] | None = None
    expandedlicensing_standardLicenseHeader: str | None = None
    expandedlicensing_standardLicenseTemplate: str | None = None
    simplelicensing_licenseText: str


class ExpandedlicensingOrLaterOperatorProps(ExpandedlicensingExtendableLicenseProps):
    expandedlicensing_subjectLicense: (
        PropExpandedlicensingOrLaterOperatorExpandedlicensingSubjectLicense
    )


class ExpandedlicensingIndividualLicensingInfo(ExpandedlicensingIndividualLicensingInfoProps):
    model_config = ConfigDict(
        regex_engine="python-re",
    )
    spdxId: constr(pattern=r"^(?!_:).+:.+")
    type: Type54


class ExpandedlicensingWithAdditionOperator(ExpandedlicensingWithAdditionOperatorProps):
    model_config = ConfigDict(
        regex_engine="python-re",
    )
    spdxId: constr(pattern=r"^(?!_:).+:.+")
    type: Type57


class SimplelicensingSimpleLicensingTextDerived(
    RootModel[SimplelicensingSimpleLicensingText | str]
):
    model_config = ConfigDict(
        regex_engine="python-re",
    )
    root: (
        SimplelicensingSimpleLicensingText
        | constr(pattern=r"^(?!_:).+:.+")
        | constr(pattern=r"^_:.+")
    )


class BuildBuildDerived(RootModel[BuildBuild | str]):
    model_config = ConfigDict(
        regex_engine="python-re",
    )
    root: BuildBuild | constr(pattern=r"^(?!_:).+:.+") | constr(pattern=r"^_:.+")


class Organization(OrganizationProps):
    model_config = ConfigDict(
        regex_engine="python-re",
    )
    spdxId: constr(pattern=r"^(?!_:).+:.+")
    type: Type48


class Person(PersonProps):
    model_config = ConfigDict(
        regex_engine="python-re",
    )
    spdxId: constr(pattern=r"^(?!_:).+:.+")
    type: Type49


class SoftwareAgent(SoftwareAgentProps):
    model_config = ConfigDict(
        regex_engine="python-re",
    )
    spdxId: constr(pattern=r"^(?!_:).+:.+")
    type: Type50


class AnnotationDerived(RootModel[Annotation | str]):
    model_config = ConfigDict(
        regex_engine="python-re",
    )
    root: Annotation | constr(pattern=r"^(?!_:).+:.+") | constr(pattern=r"^_:.+")


class SecurityVulnerability(SecurityVulnerabilityProps):
    model_config = ConfigDict(
        regex_engine="python-re",
    )
    spdxId: constr(pattern=r"^(?!_:).+:.+")
    type: Type65


class SoftwareFileProps(SoftwareSoftwareArtifactProps):
    contentType: constr(pattern=r"^[^\/]+\/[^\/]+$") | None = None
    software_fileKind: PropSoftwareFileSoftwareFileKind | None = None


class SoftwarePackageProps(SoftwareSoftwareArtifactProps):
    software_downloadLocation: str | None = None
    software_homePage: str | None = None
    software_packageUrl: str | None = None
    software_packageVersion: str | None = None
    software_sourceInfo: str | None = None


class SoftwareSnippetProps(SoftwareSoftwareArtifactProps):
    model_config = ConfigDict(
        regex_engine="python-re",
    )
    software_byteRange: (
        PositiveIntegerRange | constr(pattern=r"^(?!_:).+:.+") | constr(pattern=r"^_:.+") | None
    ) = None
    software_lineRange: (
        PositiveIntegerRange | constr(pattern=r"^(?!_:).+:.+") | constr(pattern=r"^_:.+") | None
    ) = None
    software_snippetFromFile: PropSoftwareSnippetSoftwareSnippetFromFile


class PropSpdxDocumentImport(RootModel[ExternalMap | str]):
    model_config = ConfigDict(
        regex_engine="python-re",
    )
    root: ExternalMap | constr(pattern=r"^(?!_:).+:.+") | constr(pattern=r"^_:.+")


class SpdxDocumentDerived(RootModel[SpdxDocument | str]):
    model_config = ConfigDict(
        regex_engine="python-re",
    )
    root: SpdxDocument | constr(pattern=r"^(?!_:).+:.+") | constr(pattern=r"^_:.+")


class Bom(BomProps):
    model_config = ConfigDict(
        regex_engine="python-re",
    )
    spdxId: constr(pattern=r"^(?!_:).+:.+")
    type: Type66


class SoftwareSbomProps(BomProps):
    software_sbomType: list[PropSoftwareSbomSoftwareSbomType] | None = None


class SecurityCvssV2VulnAssessmentRelationship(SecurityCvssV2VulnAssessmentRelationshipProps):
    model_config = ConfigDict(
        regex_engine="python-re",
    )
    spdxId: constr(pattern=r"^(?!_:).+:.+")
    type: Type59


class SecurityCvssV3VulnAssessmentRelationship(SecurityCvssV3VulnAssessmentRelationshipProps):
    model_config = ConfigDict(
        regex_engine="python-re",
    )
    spdxId: constr(pattern=r"^(?!_:).+:.+")
    type: Type60


class SecurityCvssV4VulnAssessmentRelationship(SecurityCvssV4VulnAssessmentRelationshipProps):
    model_config = ConfigDict(
        regex_engine="python-re",
    )
    spdxId: constr(pattern=r"^(?!_:).+:.+")
    type: Type61


class SecurityEpssVulnAssessmentRelationship(SecurityEpssVulnAssessmentRelationshipProps):
    model_config = ConfigDict(
        regex_engine="python-re",
    )
    spdxId: constr(pattern=r"^(?!_:).+:.+")
    type: Type62


class SecurityExploitCatalogVulnAssessmentRelationship(
    SecurityExploitCatalogVulnAssessmentRelationshipProps
):
    model_config = ConfigDict(
        regex_engine="python-re",
    )
    spdxId: constr(pattern=r"^(?!_:).+:.+")
    type: Type63


class SecuritySsvcVulnAssessmentRelationship(SecuritySsvcVulnAssessmentRelationshipProps):
    model_config = ConfigDict(
        regex_engine="python-re",
    )
    spdxId: constr(pattern=r"^(?!_:).+:.+")
    type: Type64


class SecurityVexAffectedVulnAssessmentRelationshipProps(
    SecurityVexVulnAssessmentRelationshipProps
):
    security_actionStatement: str
    security_actionStatementTime: (
        PropSecurityVexAffectedVulnAssessmentRelationshipSecurityActionStatementTime | None
    ) = None


class SecurityVexFixedVulnAssessmentRelationshipProps(SecurityVexVulnAssessmentRelationshipProps):
    pass


class SecurityVexNotAffectedVulnAssessmentRelationshipProps(
    SecurityVexVulnAssessmentRelationshipProps
):
    security_impactStatement: str | None = None
    security_impactStatementTime: (
        PropSecurityVexNotAffectedVulnAssessmentRelationshipSecurityImpactStatementTime | None
    ) = None
    security_justificationType: (
        PropSecurityVexNotAffectedVulnAssessmentRelationshipSecurityJustificationType | None
    ) = None


class SecurityVexUnderInvestigationVulnAssessmentRelationshipProps(
    SecurityVexFixedVulnAssessmentRelationshipProps
):
    pass


class LifecycleScopedRelationshipDerived(RootModel[LifecycleScopedRelationship | str]):
    model_config = ConfigDict(
        regex_engine="python-re",
    )
    root: LifecycleScopedRelationship | constr(pattern=r"^(?!_:).+:.+") | constr(pattern=r"^_:.+")


class PropCreationInfoCreatedUsing(RootModel[Tool | str]):
    model_config = ConfigDict(
        regex_engine="python-re",
    )
    root: Tool | constr(pattern=r"^(?!_:).+:.+") | constr(pattern=r"^_:.+")


class ExpandedlicensingListedLicenseExceptionDerived(
    RootModel[ExpandedlicensingListedLicenseException | str]
):
    model_config = ConfigDict(
        regex_engine="python-re",
    )
    root: (
        ExpandedlicensingListedLicenseException
        | constr(pattern=r"^(?!_:).+:.+")
        | constr(pattern=r"^_:.+")
    )


class ExpandedlicensingCustomLicenseAdditionDerived(
    RootModel[ExpandedlicensingCustomLicenseAddition | str]
):
    model_config = ConfigDict(
        regex_engine="python-re",
    )
    root: (
        ExpandedlicensingCustomLicenseAddition
        | constr(pattern=r"^(?!_:).+:.+")
        | constr(pattern=r"^_:.+")
    )


class SimplelicensingLicenseExpressionDerived(RootModel[SimplelicensingLicenseExpression | str]):
    model_config = ConfigDict(
        regex_engine="python-re",
    )
    root: (
        SimplelicensingLicenseExpression
        | constr(pattern=r"^(?!_:).+:.+")
        | constr(pattern=r"^_:.+")
    )


class ExpandedlicensingConjunctiveLicenseSetDerived(
    RootModel[ExpandedlicensingConjunctiveLicenseSet | str]
):
    model_config = ConfigDict(
        regex_engine="python-re",
    )
    root: (
        ExpandedlicensingConjunctiveLicenseSet
        | constr(pattern=r"^(?!_:).+:.+")
        | constr(pattern=r"^_:.+")
    )


class ExpandedlicensingDisjunctiveLicenseSetDerived(
    RootModel[ExpandedlicensingDisjunctiveLicenseSet | str]
):
    model_config = ConfigDict(
        regex_engine="python-re",
    )
    root: (
        ExpandedlicensingDisjunctiveLicenseSet
        | constr(pattern=r"^(?!_:).+:.+")
        | constr(pattern=r"^_:.+")
    )


class ExpandedlicensingListedLicenseProps(ExpandedlicensingLicenseProps):
    expandedlicensing_deprecatedVersion: str | None = None
    expandedlicensing_listVersionAdded: str | None = None


class ExpandedlicensingCustomLicenseProps(ExpandedlicensingLicenseProps):
    pass


class ExpandedlicensingOrLaterOperator(ExpandedlicensingOrLaterOperatorProps):
    model_config = ConfigDict(
        regex_engine="python-re",
    )
    spdxId: constr(pattern=r"^(?!_:).+:.+")
    type: Type56


class ExpandedlicensingIndividualLicensingInfoDerived(
    RootModel[
        ExpandedlicensingIndividualLicensingInfo
        | Literal["expandedlicensing_NoAssertionLicense"]
        | Literal["expandedlicensing_NoneLicense"]
        | str
    ]
):
    model_config = ConfigDict(
        regex_engine="python-re",
    )
    root: (
        ExpandedlicensingIndividualLicensingInfo
        | Literal["expandedlicensing_NoAssertionLicense"]
        | Literal["expandedlicensing_NoneLicense"]
        | constr(pattern=r"^(?!_:).+:.+")
        | constr(pattern=r"^_:.+")
    )


class ExpandedlicensingWithAdditionOperatorDerived(
    RootModel[ExpandedlicensingWithAdditionOperator | str]
):
    model_config = ConfigDict(
        regex_engine="python-re",
    )
    root: (
        ExpandedlicensingWithAdditionOperator
        | constr(pattern=r"^(?!_:).+:.+")
        | constr(pattern=r"^_:.+")
    )


class OrganizationDerived(RootModel[Organization | Literal["SpdxOrganization"] | str]):
    model_config = ConfigDict(
        regex_engine="python-re",
    )
    root: (
        Organization
        | Literal["SpdxOrganization"]
        | constr(pattern=r"^(?!_:).+:.+")
        | constr(pattern=r"^_:.+")
    )


class PersonDerived(RootModel[Person | str]):
    model_config = ConfigDict(
        regex_engine="python-re",
    )
    root: Person | constr(pattern=r"^(?!_:).+:.+") | constr(pattern=r"^_:.+")


class SoftwareAgentDerived(RootModel[SoftwareAgent | str]):
    model_config = ConfigDict(
        regex_engine="python-re",
    )
    root: SoftwareAgent | constr(pattern=r"^(?!_:).+:.+") | constr(pattern=r"^_:.+")


class SecurityVulnerabilityDerived(RootModel[SecurityVulnerability | str]):
    model_config = ConfigDict(
        regex_engine="python-re",
    )
    root: SecurityVulnerability | constr(pattern=r"^(?!_:).+:.+") | constr(pattern=r"^_:.+")


class SoftwareFile(SoftwareFileProps):
    model_config = ConfigDict(
        regex_engine="python-re",
    )
    spdxId: constr(pattern=r"^(?!_:).+:.+")
    type: Type72


class SoftwarePackage(SoftwarePackageProps):
    model_config = ConfigDict(
        regex_engine="python-re",
    )
    spdxId: constr(pattern=r"^(?!_:).+:.+")
    type: Type73


class AiAIPackageProps(SoftwarePackageProps):
    model_config = ConfigDict(
        regex_engine="python-re",
    )
    ai_autonomyType: PropAiAIPackageAiAutonomyType | None = None
    ai_domain: list[str] | None = None
    ai_energyConsumption: (
        AiEnergyConsumption | constr(pattern=r"^(?!_:).+:.+") | constr(pattern=r"^_:.+") | None
    ) = None
    ai_hyperparameter: (
        list[DictionaryEntry | constr(pattern=r"^(?!_:).+:.+") | constr(pattern=r"^_:.+")] | None
    ) = None
    ai_informationAboutApplication: str | None = None
    ai_informationAboutTraining: str | None = None
    ai_limitation: str | None = None
    ai_metric: (
        list[DictionaryEntry | constr(pattern=r"^(?!_:).+:.+") | constr(pattern=r"^_:.+")] | None
    ) = None
    ai_metricDecisionThreshold: (
        list[DictionaryEntry | constr(pattern=r"^(?!_:).+:.+") | constr(pattern=r"^_:.+")] | None
    ) = None
    ai_modelDataPreprocessing: list[str] | None = None
    ai_modelExplainability: list[str] | None = None
    ai_safetyRiskAssessment: PropAiAIPackageAiSafetyRiskAssessment | None = None
    ai_standardCompliance: list[str] | None = None
    ai_typeOfModel: list[str] | None = None
    ai_useSensitivePersonalInformation: PropAiAIPackageAiAutonomyType | None = None


class DatasetDatasetPackageProps(SoftwarePackageProps):
    model_config = ConfigDict(
        regex_engine="python-re",
    )
    dataset_anonymizationMethodUsed: list[str] | None = None
    dataset_confidentialityLevel: PropDatasetDatasetPackageDatasetConfidentialityLevel | None = None
    dataset_dataCollectionProcess: str | None = None
    dataset_dataPreprocessing: list[str] | None = None
    dataset_datasetAvailability: PropDatasetDatasetPackageDatasetDatasetAvailability | None = None
    dataset_datasetNoise: str | None = None
    dataset_datasetSize: conint(ge=0) | None = None
    dataset_datasetType: DatasetDatasetType1
    dataset_datasetUpdateMechanism: str | None = None
    dataset_hasSensitivePersonalInformation: PropAiAIPackageAiAutonomyType | None = None
    dataset_intendedUse: str | None = None
    dataset_knownBias: list[str] | None = None
    dataset_sensor: (
        list[DictionaryEntry | constr(pattern=r"^(?!_:).+:.+") | constr(pattern=r"^_:.+")] | None
    ) = None


class SoftwareSnippet(SoftwareSnippetProps):
    model_config = ConfigDict(
        regex_engine="python-re",
    )
    spdxId: constr(pattern=r"^(?!_:).+:.+")
    type: Type75


class SoftwareSbom(SoftwareSbomProps):
    model_config = ConfigDict(
        regex_engine="python-re",
    )
    spdxId: constr(pattern=r"^(?!_:).+:.+")
    type: Type74


class SecurityCvssV2VulnAssessmentRelationshipDerived(
    RootModel[SecurityCvssV2VulnAssessmentRelationship | str]
):
    model_config = ConfigDict(
        regex_engine="python-re",
    )
    root: (
        SecurityCvssV2VulnAssessmentRelationship
        | constr(pattern=r"^(?!_:).+:.+")
        | constr(pattern=r"^_:.+")
    )


class SecurityCvssV3VulnAssessmentRelationshipDerived(
    RootModel[SecurityCvssV3VulnAssessmentRelationship | str]
):
    model_config = ConfigDict(
        regex_engine="python-re",
    )
    root: (
        SecurityCvssV3VulnAssessmentRelationship
        | constr(pattern=r"^(?!_:).+:.+")
        | constr(pattern=r"^_:.+")
    )


class SecurityCvssV4VulnAssessmentRelationshipDerived(
    RootModel[SecurityCvssV4VulnAssessmentRelationship | str]
):
    model_config = ConfigDict(
        regex_engine="python-re",
    )
    root: (
        SecurityCvssV4VulnAssessmentRelationship
        | constr(pattern=r"^(?!_:).+:.+")
        | constr(pattern=r"^_:.+")
    )


class SecurityEpssVulnAssessmentRelationshipDerived(
    RootModel[SecurityEpssVulnAssessmentRelationship | str]
):
    model_config = ConfigDict(
        regex_engine="python-re",
    )
    root: (
        SecurityEpssVulnAssessmentRelationship
        | constr(pattern=r"^(?!_:).+:.+")
        | constr(pattern=r"^_:.+")
    )


class SecurityExploitCatalogVulnAssessmentRelationshipDerived(
    RootModel[SecurityExploitCatalogVulnAssessmentRelationship | str]
):
    model_config = ConfigDict(
        regex_engine="python-re",
    )
    root: (
        SecurityExploitCatalogVulnAssessmentRelationship
        | constr(pattern=r"^(?!_:).+:.+")
        | constr(pattern=r"^_:.+")
    )


class SecuritySsvcVulnAssessmentRelationshipDerived(
    RootModel[SecuritySsvcVulnAssessmentRelationship | str]
):
    model_config = ConfigDict(
        regex_engine="python-re",
    )
    root: (
        SecuritySsvcVulnAssessmentRelationship
        | constr(pattern=r"^(?!_:).+:.+")
        | constr(pattern=r"^_:.+")
    )


class SecurityVexAffectedVulnAssessmentRelationship(
    SecurityVexAffectedVulnAssessmentRelationshipProps
):
    model_config = ConfigDict(
        regex_engine="python-re",
    )
    spdxId: constr(pattern=r"^(?!_:).+:.+")
    type: Type68


class SecurityVexFixedVulnAssessmentRelationship(SecurityVexFixedVulnAssessmentRelationshipProps):
    model_config = ConfigDict(
        regex_engine="python-re",
    )
    spdxId: constr(pattern=r"^(?!_:).+:.+")
    type: Type69


class SecurityVexNotAffectedVulnAssessmentRelationship(
    SecurityVexNotAffectedVulnAssessmentRelationshipProps
):
    model_config = ConfigDict(
        regex_engine="python-re",
    )
    spdxId: constr(pattern=r"^(?!_:).+:.+")
    type: Type70


class SecurityVexUnderInvestigationVulnAssessmentRelationship(
    SecurityVexUnderInvestigationVulnAssessmentRelationshipProps
):
    model_config = ConfigDict(
        regex_engine="python-re",
    )
    spdxId: constr(pattern=r"^(?!_:).+:.+")
    type: Type71


class PropExpandedlicensingWithAdditionOperatorExpandedlicensingSubjectAddition(
    RootModel[
        ExpandedlicensingCustomLicenseAddition | ExpandedlicensingListedLicenseException | str
    ]
):
    model_config = ConfigDict(
        regex_engine="python-re",
    )
    root: (
        ExpandedlicensingCustomLicenseAddition
        | ExpandedlicensingListedLicenseException
        | constr(pattern=r"^(?!_:).+:.+")
        | constr(pattern=r"^_:.+")
    )


class ExpandedlicensingListedLicense(ExpandedlicensingListedLicenseProps):
    model_config = ConfigDict(
        regex_engine="python-re",
    )
    spdxId: constr(pattern=r"^(?!_:).+:.+")
    type: Type55


class ExpandedlicensingCustomLicense(ExpandedlicensingCustomLicenseProps):
    model_config = ConfigDict(
        regex_engine="python-re",
    )
    spdxId: constr(pattern=r"^(?!_:).+:.+")
    type: Type67


class ExpandedlicensingOrLaterOperatorDerived(RootModel[ExpandedlicensingOrLaterOperator | str]):
    model_config = ConfigDict(
        regex_engine="python-re",
    )
    root: (
        ExpandedlicensingOrLaterOperator
        | constr(pattern=r"^(?!_:).+:.+")
        | constr(pattern=r"^_:.+")
    )


class PropCreationInfoCreatedBy(
    RootModel[Organization | Person | SoftwareAgent | Agent | Literal["SpdxOrganization"] | str]
):
    model_config = ConfigDict(
        regex_engine="python-re",
    )
    root: (
        Organization
        | Person
        | SoftwareAgent
        | Agent
        | Literal["SpdxOrganization"]
        | constr(pattern=r"^(?!_:).+:.+")
        | constr(pattern=r"^_:.+")
    )


class PropSecurityVulnAssessmentRelationshipSuppliedBy(
    RootModel[Organization | Person | SoftwareAgent | Agent | Literal["SpdxOrganization"] | str]
):
    model_config = ConfigDict(
        regex_engine="python-re",
    )
    root: (
        Organization
        | Person
        | SoftwareAgent
        | Agent
        | Literal["SpdxOrganization"]
        | constr(pattern=r"^(?!_:).+:.+")
        | constr(pattern=r"^_:.+")
    )


class PropArtifactOriginatedBy(
    RootModel[Organization | Person | SoftwareAgent | Agent | Literal["SpdxOrganization"] | str]
):
    model_config = ConfigDict(
        regex_engine="python-re",
    )
    root: (
        Organization
        | Person
        | SoftwareAgent
        | Agent
        | Literal["SpdxOrganization"]
        | constr(pattern=r"^(?!_:).+:.+")
        | constr(pattern=r"^_:.+")
    )


class PropArtifactSuppliedBy(
    RootModel[Organization | Person | SoftwareAgent | Agent | Literal["SpdxOrganization"] | str]
):
    model_config = ConfigDict(
        regex_engine="python-re",
    )
    root: (
        Organization
        | Person
        | SoftwareAgent
        | Agent
        | Literal["SpdxOrganization"]
        | constr(pattern=r"^(?!_:).+:.+")
        | constr(pattern=r"^_:.+")
    )


class AiAIPackage(AiAIPackageProps):
    model_config = ConfigDict(
        regex_engine="python-re",
    )
    spdxId: constr(pattern=r"^(?!_:).+:.+")
    type: Type76


class DatasetDatasetPackage(DatasetDatasetPackageProps):
    model_config = ConfigDict(
        regex_engine="python-re",
    )
    spdxId: constr(pattern=r"^(?!_:).+:.+")
    type: Type77


class SoftwareSnippetDerived(RootModel[SoftwareSnippet | str]):
    model_config = ConfigDict(
        regex_engine="python-re",
    )
    root: SoftwareSnippet | constr(pattern=r"^(?!_:).+:.+") | constr(pattern=r"^_:.+")


class ElementCollectionDerived(RootModel[Bom | Bundle | SpdxDocument | SoftwareSbom | str]):
    model_config = ConfigDict(
        regex_engine="python-re",
    )
    root: (
        Bom
        | Bundle
        | SpdxDocument
        | SoftwareSbom
        | constr(pattern=r"^(?!_:).+:.+")
        | constr(pattern=r"^_:.+")
    )


class BundleDerived(RootModel[Bom | SoftwareSbom | Bundle | str]):
    model_config = ConfigDict(
        regex_engine="python-re",
    )
    root: Bom | SoftwareSbom | Bundle | constr(pattern=r"^(?!_:).+:.+") | constr(pattern=r"^_:.+")


class BomDerived(RootModel[SoftwareSbom | Bom | str]):
    model_config = ConfigDict(
        regex_engine="python-re",
    )
    root: SoftwareSbom | Bom | constr(pattern=r"^(?!_:).+:.+") | constr(pattern=r"^_:.+")


class SoftwareSbomDerived(RootModel[SoftwareSbom | str]):
    model_config = ConfigDict(
        regex_engine="python-re",
    )
    root: SoftwareSbom | constr(pattern=r"^(?!_:).+:.+") | constr(pattern=r"^_:.+")


class SecurityVexAffectedVulnAssessmentRelationshipDerived(
    RootModel[SecurityVexAffectedVulnAssessmentRelationship | str]
):
    model_config = ConfigDict(
        regex_engine="python-re",
    )
    root: (
        SecurityVexAffectedVulnAssessmentRelationship
        | constr(pattern=r"^(?!_:).+:.+")
        | constr(pattern=r"^_:.+")
    )


class SecurityVexFixedVulnAssessmentRelationshipDerived(
    RootModel[SecurityVexFixedVulnAssessmentRelationship | str]
):
    model_config = ConfigDict(
        regex_engine="python-re",
    )
    root: (
        SecurityVexFixedVulnAssessmentRelationship
        | constr(pattern=r"^(?!_:).+:.+")
        | constr(pattern=r"^_:.+")
    )


class SecurityVexNotAffectedVulnAssessmentRelationshipDerived(
    RootModel[SecurityVexNotAffectedVulnAssessmentRelationship | str]
):
    model_config = ConfigDict(
        regex_engine="python-re",
    )
    root: (
        SecurityVexNotAffectedVulnAssessmentRelationship
        | constr(pattern=r"^(?!_:).+:.+")
        | constr(pattern=r"^_:.+")
    )


class RelationshipDerived(
    RootModel[
        LifecycleScopedRelationship
        | SecurityCvssV2VulnAssessmentRelationship
        | SecurityCvssV3VulnAssessmentRelationship
        | SecurityCvssV4VulnAssessmentRelationship
        | SecurityEpssVulnAssessmentRelationship
        | SecurityExploitCatalogVulnAssessmentRelationship
        | SecuritySsvcVulnAssessmentRelationship
        | SecurityVexAffectedVulnAssessmentRelationship
        | SecurityVexFixedVulnAssessmentRelationship
        | SecurityVexNotAffectedVulnAssessmentRelationship
        | SecurityVexUnderInvestigationVulnAssessmentRelationship
        | Relationship
        | str
    ]
):
    model_config = ConfigDict(
        regex_engine="python-re",
    )
    root: (
        LifecycleScopedRelationship
        | SecurityCvssV2VulnAssessmentRelationship
        | SecurityCvssV3VulnAssessmentRelationship
        | SecurityCvssV4VulnAssessmentRelationship
        | SecurityEpssVulnAssessmentRelationship
        | SecurityExploitCatalogVulnAssessmentRelationship
        | SecuritySsvcVulnAssessmentRelationship
        | SecurityVexAffectedVulnAssessmentRelationship
        | SecurityVexFixedVulnAssessmentRelationship
        | SecurityVexNotAffectedVulnAssessmentRelationship
        | SecurityVexUnderInvestigationVulnAssessmentRelationship
        | Relationship
        | constr(pattern=r"^(?!_:).+:.+")
        | constr(pattern=r"^_:.+")
    )


class SecurityVulnAssessmentRelationshipDerived(
    RootModel[
        SecurityCvssV2VulnAssessmentRelationship
        | SecurityCvssV3VulnAssessmentRelationship
        | SecurityCvssV4VulnAssessmentRelationship
        | SecurityEpssVulnAssessmentRelationship
        | SecurityExploitCatalogVulnAssessmentRelationship
        | SecuritySsvcVulnAssessmentRelationship
        | SecurityVexAffectedVulnAssessmentRelationship
        | SecurityVexFixedVulnAssessmentRelationship
        | SecurityVexNotAffectedVulnAssessmentRelationship
        | SecurityVexUnderInvestigationVulnAssessmentRelationship
        | str
    ]
):
    model_config = ConfigDict(
        regex_engine="python-re",
    )
    root: (
        SecurityCvssV2VulnAssessmentRelationship
        | SecurityCvssV3VulnAssessmentRelationship
        | SecurityCvssV4VulnAssessmentRelationship
        | SecurityEpssVulnAssessmentRelationship
        | SecurityExploitCatalogVulnAssessmentRelationship
        | SecuritySsvcVulnAssessmentRelationship
        | SecurityVexAffectedVulnAssessmentRelationship
        | SecurityVexFixedVulnAssessmentRelationship
        | SecurityVexNotAffectedVulnAssessmentRelationship
        | SecurityVexUnderInvestigationVulnAssessmentRelationship
        | constr(pattern=r"^(?!_:).+:.+")
        | constr(pattern=r"^_:.+")
    )


class SecurityVexVulnAssessmentRelationshipDerived(
    RootModel[
        SecurityVexAffectedVulnAssessmentRelationship
        | SecurityVexFixedVulnAssessmentRelationship
        | SecurityVexNotAffectedVulnAssessmentRelationship
        | SecurityVexUnderInvestigationVulnAssessmentRelationship
        | str
    ]
):
    model_config = ConfigDict(
        regex_engine="python-re",
    )
    root: (
        SecurityVexAffectedVulnAssessmentRelationship
        | SecurityVexFixedVulnAssessmentRelationship
        | SecurityVexNotAffectedVulnAssessmentRelationship
        | SecurityVexUnderInvestigationVulnAssessmentRelationship
        | constr(pattern=r"^(?!_:).+:.+")
        | constr(pattern=r"^_:.+")
    )


class SecurityVexUnderInvestigationVulnAssessmentRelationshipDerived(
    RootModel[SecurityVexUnderInvestigationVulnAssessmentRelationship | str]
):
    model_config = ConfigDict(
        regex_engine="python-re",
    )
    root: (
        SecurityVexUnderInvestigationVulnAssessmentRelationship
        | constr(pattern=r"^(?!_:).+:.+")
        | constr(pattern=r"^_:.+")
    )


class ExpandedlicensingListedLicenseDerived(RootModel[ExpandedlicensingListedLicense | str]):
    model_config = ConfigDict(
        regex_engine="python-re",
    )
    root: (
        ExpandedlicensingListedLicense | constr(pattern=r"^(?!_:).+:.+") | constr(pattern=r"^_:.+")
    )


class ExpandedlicensingCustomLicenseDerived(RootModel[ExpandedlicensingCustomLicense | str]):
    model_config = ConfigDict(
        regex_engine="python-re",
    )
    root: (
        ExpandedlicensingCustomLicense | constr(pattern=r"^(?!_:).+:.+") | constr(pattern=r"^_:.+")
    )


class PropSoftwareSnippetSoftwareSnippetFromFile(RootModel[SoftwareFile | str]):
    model_config = ConfigDict(
        regex_engine="python-re",
    )
    root: SoftwareFile | constr(pattern=r"^(?!_:).+:.+") | constr(pattern=r"^_:.+")


class AiAIPackageDerived(RootModel[AiAIPackage | str]):
    model_config = ConfigDict(
        regex_engine="python-re",
    )
    root: AiAIPackage | constr(pattern=r"^(?!_:).+:.+") | constr(pattern=r"^_:.+")


class SoftwarePackageDerived(
    RootModel[AiAIPackage | DatasetDatasetPackage | SoftwarePackage | str]
):
    model_config = ConfigDict(
        regex_engine="python-re",
    )
    root: (
        AiAIPackage
        | DatasetDatasetPackage
        | SoftwarePackage
        | constr(pattern=r"^(?!_:).+:.+")
        | constr(pattern=r"^_:.+")
    )


class DatasetDatasetPackageDerived(RootModel[DatasetDatasetPackage | str]):
    model_config = ConfigDict(
        regex_engine="python-re",
    )
    root: DatasetDatasetPackage | constr(pattern=r"^(?!_:).+:.+") | constr(pattern=r"^_:.+")


class AnyClass(
    RootModel[
        AiEnergyConsumption
        | AiEnergyConsumptionDescription
        | AiEnergyUnitType
        | AiSafetyRiskAssessmentType
        | AnnotationType
        | CreationInfo
        | DictionaryEntry
        | ExternalIdentifier
        | ExternalIdentifierType
        | ExternalMap
        | ExternalRef
        | ExternalRefType
        | HashAlgorithm
        | IndividualElement
        | LifecycleScopeType
        | NamespaceMap
        | PackageVerificationCode
        | PositiveIntegerRange
        | PresenceType
        | ProfileIdentifierType
        | Relationship
        | RelationshipCompleteness
        | RelationshipType
        | SpdxDocument
        | SupportType
        | Tool
        | DatasetConfidentialityLevelType
        | DatasetDatasetAvailabilityType
        | DatasetDatasetType
        | ExpandedlicensingListedLicenseException
        | ExtensionCdxPropertyEntry
        | SecurityCvssSeverityType
        | SecurityExploitCatalogType
        | SecuritySsvcDecisionType
        | SecurityVexJustificationType
        | SimplelicensingLicenseExpression
        | SimplelicensingSimpleLicensingText
        | SoftwareContentIdentifier
        | SoftwareContentIdentifierType
        | SoftwareFileKindType
        | SoftwareSbomType
        | SoftwareSoftwarePurpose
        | BuildBuild
        | Agent
        | Annotation
        | Bundle
        | Hash
        | LifecycleScopedRelationship
        | Organization
        | Person
        | SoftwareAgent
        | ExpandedlicensingConjunctiveLicenseSet
        | ExpandedlicensingCustomLicenseAddition
        | ExpandedlicensingDisjunctiveLicenseSet
        | ExpandedlicensingIndividualLicensingInfo
        | ExpandedlicensingListedLicense
        | ExpandedlicensingOrLaterOperator
        | ExpandedlicensingWithAdditionOperator
        | ExtensionCdxPropertiesExtension
        | SecurityCvssV2VulnAssessmentRelationship
        | SecurityCvssV3VulnAssessmentRelationship
        | SecurityCvssV4VulnAssessmentRelationship
        | SecurityEpssVulnAssessmentRelationship
        | SecurityExploitCatalogVulnAssessmentRelationship
        | SecuritySsvcVulnAssessmentRelationship
        | SecurityVulnerability
        | Bom
        | ExpandedlicensingCustomLicense
        | SecurityVexAffectedVulnAssessmentRelationship
        | SecurityVexFixedVulnAssessmentRelationship
        | SecurityVexNotAffectedVulnAssessmentRelationship
        | SecurityVexUnderInvestigationVulnAssessmentRelationship
        | SoftwareFile
        | SoftwarePackage
        | SoftwareSbom
        | SoftwareSnippet
        | AiAIPackage
        | DatasetDatasetPackage
    ]
):
    root: (
        AiEnergyConsumption
        | AiEnergyConsumptionDescription
        | AiEnergyUnitType
        | AiSafetyRiskAssessmentType
        | AnnotationType
        | CreationInfo
        | DictionaryEntry
        | ExternalIdentifier
        | ExternalIdentifierType
        | ExternalMap
        | ExternalRef
        | ExternalRefType
        | HashAlgorithm
        | IndividualElement
        | LifecycleScopeType
        | NamespaceMap
        | PackageVerificationCode
        | PositiveIntegerRange
        | PresenceType
        | ProfileIdentifierType
        | Relationship
        | RelationshipCompleteness
        | RelationshipType
        | SpdxDocument
        | SupportType
        | Tool
        | DatasetConfidentialityLevelType
        | DatasetDatasetAvailabilityType
        | DatasetDatasetType
        | ExpandedlicensingListedLicenseException
        | ExtensionCdxPropertyEntry
        | SecurityCvssSeverityType
        | SecurityExploitCatalogType
        | SecuritySsvcDecisionType
        | SecurityVexJustificationType
        | SimplelicensingLicenseExpression
        | SimplelicensingSimpleLicensingText
        | SoftwareContentIdentifier
        | SoftwareContentIdentifierType
        | SoftwareFileKindType
        | SoftwareSbomType
        | SoftwareSoftwarePurpose
        | BuildBuild
        | Agent
        | Annotation
        | Bundle
        | Hash
        | LifecycleScopedRelationship
        | Organization
        | Person
        | SoftwareAgent
        | ExpandedlicensingConjunctiveLicenseSet
        | ExpandedlicensingCustomLicenseAddition
        | ExpandedlicensingDisjunctiveLicenseSet
        | ExpandedlicensingIndividualLicensingInfo
        | ExpandedlicensingListedLicense
        | ExpandedlicensingOrLaterOperator
        | ExpandedlicensingWithAdditionOperator
        | ExtensionCdxPropertiesExtension
        | SecurityCvssV2VulnAssessmentRelationship
        | SecurityCvssV3VulnAssessmentRelationship
        | SecurityCvssV4VulnAssessmentRelationship
        | SecurityEpssVulnAssessmentRelationship
        | SecurityExploitCatalogVulnAssessmentRelationship
        | SecuritySsvcVulnAssessmentRelationship
        | SecurityVulnerability
        | Bom
        | ExpandedlicensingCustomLicense
        | SecurityVexAffectedVulnAssessmentRelationship
        | SecurityVexFixedVulnAssessmentRelationship
        | SecurityVexNotAffectedVulnAssessmentRelationship
        | SecurityVexUnderInvestigationVulnAssessmentRelationship
        | SoftwareFile
        | SoftwarePackage
        | SoftwareSbom
        | SoftwareSnippet
        | AiAIPackage
        | DatasetDatasetPackage
    )


class PropSpdxDocumentDataLicense(
    RootModel[
        ExpandedlicensingConjunctiveLicenseSet
        | ExpandedlicensingCustomLicense
        | ExpandedlicensingDisjunctiveLicenseSet
        | ExpandedlicensingIndividualLicensingInfo
        | ExpandedlicensingListedLicense
        | ExpandedlicensingOrLaterOperator
        | ExpandedlicensingWithAdditionOperator
        | SimplelicensingLicenseExpression
        | Literal["expandedlicensing_NoAssertionLicense"]
        | Literal["expandedlicensing_NoneLicense"]
        | str
    ]
):
    model_config = ConfigDict(
        regex_engine="python-re",
    )
    root: (
        ExpandedlicensingConjunctiveLicenseSet
        | ExpandedlicensingCustomLicense
        | ExpandedlicensingDisjunctiveLicenseSet
        | ExpandedlicensingIndividualLicensingInfo
        | ExpandedlicensingListedLicense
        | ExpandedlicensingOrLaterOperator
        | ExpandedlicensingWithAdditionOperator
        | SimplelicensingLicenseExpression
        | Literal["expandedlicensing_NoAssertionLicense"]
        | Literal["expandedlicensing_NoneLicense"]
        | constr(pattern=r"^(?!_:).+:.+")
        | constr(pattern=r"^_:.+")
    )


class PropExpandedlicensingConjunctiveLicenseSetExpandedlicensingMember(
    RootModel[
        ExpandedlicensingConjunctiveLicenseSet
        | ExpandedlicensingCustomLicense
        | ExpandedlicensingDisjunctiveLicenseSet
        | ExpandedlicensingIndividualLicensingInfo
        | ExpandedlicensingListedLicense
        | ExpandedlicensingOrLaterOperator
        | ExpandedlicensingWithAdditionOperator
        | SimplelicensingLicenseExpression
        | Literal["expandedlicensing_NoAssertionLicense"]
        | Literal["expandedlicensing_NoneLicense"]
        | str
    ]
):
    model_config = ConfigDict(
        regex_engine="python-re",
    )
    root: (
        ExpandedlicensingConjunctiveLicenseSet
        | ExpandedlicensingCustomLicense
        | ExpandedlicensingDisjunctiveLicenseSet
        | ExpandedlicensingIndividualLicensingInfo
        | ExpandedlicensingListedLicense
        | ExpandedlicensingOrLaterOperator
        | ExpandedlicensingWithAdditionOperator
        | SimplelicensingLicenseExpression
        | Literal["expandedlicensing_NoAssertionLicense"]
        | Literal["expandedlicensing_NoneLicense"]
        | constr(pattern=r"^(?!_:).+:.+")
        | constr(pattern=r"^_:.+")
    )


class PropExpandedlicensingDisjunctiveLicenseSetExpandedlicensingMember(
    RootModel[
        ExpandedlicensingConjunctiveLicenseSet
        | ExpandedlicensingCustomLicense
        | ExpandedlicensingDisjunctiveLicenseSet
        | ExpandedlicensingIndividualLicensingInfo
        | ExpandedlicensingListedLicense
        | ExpandedlicensingOrLaterOperator
        | ExpandedlicensingWithAdditionOperator
        | SimplelicensingLicenseExpression
        | Literal["expandedlicensing_NoAssertionLicense"]
        | Literal["expandedlicensing_NoneLicense"]
        | str
    ]
):
    model_config = ConfigDict(
        regex_engine="python-re",
    )
    root: (
        ExpandedlicensingConjunctiveLicenseSet
        | ExpandedlicensingCustomLicense
        | ExpandedlicensingDisjunctiveLicenseSet
        | ExpandedlicensingIndividualLicensingInfo
        | ExpandedlicensingListedLicense
        | ExpandedlicensingOrLaterOperator
        | ExpandedlicensingWithAdditionOperator
        | SimplelicensingLicenseExpression
        | Literal["expandedlicensing_NoAssertionLicense"]
        | Literal["expandedlicensing_NoneLicense"]
        | constr(pattern=r"^(?!_:).+:.+")
        | constr(pattern=r"^_:.+")
    )


class PropExpandedlicensingWithAdditionOperatorExpandedlicensingSubjectExtendableLicense(
    RootModel[
        ExpandedlicensingCustomLicense
        | ExpandedlicensingListedLicense
        | ExpandedlicensingOrLaterOperator
        | str
    ]
):
    model_config = ConfigDict(
        regex_engine="python-re",
    )
    root: (
        ExpandedlicensingCustomLicense
        | ExpandedlicensingListedLicense
        | ExpandedlicensingOrLaterOperator
        | constr(pattern=r"^(?!_:).+:.+")
        | constr(pattern=r"^_:.+")
    )


class PropExpandedlicensingOrLaterOperatorExpandedlicensingSubjectLicense(
    RootModel[ExpandedlicensingCustomLicense | ExpandedlicensingListedLicense | str]
):
    model_config = ConfigDict(
        regex_engine="python-re",
    )
    root: (
        ExpandedlicensingCustomLicense
        | ExpandedlicensingListedLicense
        | constr(pattern=r"^(?!_:).+:.+")
        | constr(pattern=r"^_:.+")
    )


class PropElementCollectionElement(
    RootModel[
        AiAIPackage
        | BuildBuild
        | Agent
        | Annotation
        | Bom
        | Bundle
        | IndividualElement
        | LifecycleScopedRelationship
        | Organization
        | Person
        | Relationship
        | SoftwareAgent
        | SpdxDocument
        | Tool
        | DatasetDatasetPackage
        | ExpandedlicensingConjunctiveLicenseSet
        | ExpandedlicensingCustomLicense
        | ExpandedlicensingCustomLicenseAddition
        | ExpandedlicensingDisjunctiveLicenseSet
        | ExpandedlicensingIndividualLicensingInfo
        | ExpandedlicensingListedLicense
        | ExpandedlicensingListedLicenseException
        | ExpandedlicensingOrLaterOperator
        | ExpandedlicensingWithAdditionOperator
        | SecurityCvssV2VulnAssessmentRelationship
        | SecurityCvssV3VulnAssessmentRelationship
        | SecurityCvssV4VulnAssessmentRelationship
        | SecurityEpssVulnAssessmentRelationship
        | SecurityExploitCatalogVulnAssessmentRelationship
        | SecuritySsvcVulnAssessmentRelationship
        | SecurityVexAffectedVulnAssessmentRelationship
        | SecurityVexFixedVulnAssessmentRelationship
        | SecurityVexNotAffectedVulnAssessmentRelationship
        | SecurityVexUnderInvestigationVulnAssessmentRelationship
        | SecurityVulnerability
        | SimplelicensingLicenseExpression
        | SimplelicensingSimpleLicensingText
        | SoftwareFile
        | SoftwarePackage
        | SoftwareSbom
        | SoftwareSnippet
        | Literal["NoAssertionElement"]
        | Literal["NoneElement"]
        | Literal["SpdxOrganization"]
        | Literal["expandedlicensing_NoAssertionLicense"]
        | Literal["expandedlicensing_NoneLicense"]
        | str
    ]
):
    model_config = ConfigDict(
        regex_engine="python-re",
    )
    root: (
        AiAIPackage
        | BuildBuild
        | Agent
        | Annotation
        | Bom
        | Bundle
        | IndividualElement
        | LifecycleScopedRelationship
        | Organization
        | Person
        | Relationship
        | SoftwareAgent
        | SpdxDocument
        | Tool
        | DatasetDatasetPackage
        | ExpandedlicensingConjunctiveLicenseSet
        | ExpandedlicensingCustomLicense
        | ExpandedlicensingCustomLicenseAddition
        | ExpandedlicensingDisjunctiveLicenseSet
        | ExpandedlicensingIndividualLicensingInfo
        | ExpandedlicensingListedLicense
        | ExpandedlicensingListedLicenseException
        | ExpandedlicensingOrLaterOperator
        | ExpandedlicensingWithAdditionOperator
        | SecurityCvssV2VulnAssessmentRelationship
        | SecurityCvssV3VulnAssessmentRelationship
        | SecurityCvssV4VulnAssessmentRelationship
        | SecurityEpssVulnAssessmentRelationship
        | SecurityExploitCatalogVulnAssessmentRelationship
        | SecuritySsvcVulnAssessmentRelationship
        | SecurityVexAffectedVulnAssessmentRelationship
        | SecurityVexFixedVulnAssessmentRelationship
        | SecurityVexNotAffectedVulnAssessmentRelationship
        | SecurityVexUnderInvestigationVulnAssessmentRelationship
        | SecurityVulnerability
        | SimplelicensingLicenseExpression
        | SimplelicensingSimpleLicensingText
        | SoftwareFile
        | SoftwarePackage
        | SoftwareSbom
        | SoftwareSnippet
        | Literal["NoAssertionElement"]
        | Literal["NoneElement"]
        | Literal["SpdxOrganization"]
        | Literal["expandedlicensing_NoAssertionLicense"]
        | Literal["expandedlicensing_NoneLicense"]
        | constr(pattern=r"^(?!_:).+:.+")
        | constr(pattern=r"^_:.+")
    )


class PropElementCollectionRootElement(
    RootModel[
        AiAIPackage
        | BuildBuild
        | Agent
        | Annotation
        | Bom
        | Bundle
        | IndividualElement
        | LifecycleScopedRelationship
        | Organization
        | Person
        | Relationship
        | SoftwareAgent
        | SpdxDocument
        | Tool
        | DatasetDatasetPackage
        | ExpandedlicensingConjunctiveLicenseSet
        | ExpandedlicensingCustomLicense
        | ExpandedlicensingCustomLicenseAddition
        | ExpandedlicensingDisjunctiveLicenseSet
        | ExpandedlicensingIndividualLicensingInfo
        | ExpandedlicensingListedLicense
        | ExpandedlicensingListedLicenseException
        | ExpandedlicensingOrLaterOperator
        | ExpandedlicensingWithAdditionOperator
        | SecurityCvssV2VulnAssessmentRelationship
        | SecurityCvssV3VulnAssessmentRelationship
        | SecurityCvssV4VulnAssessmentRelationship
        | SecurityEpssVulnAssessmentRelationship
        | SecurityExploitCatalogVulnAssessmentRelationship
        | SecuritySsvcVulnAssessmentRelationship
        | SecurityVexAffectedVulnAssessmentRelationship
        | SecurityVexFixedVulnAssessmentRelationship
        | SecurityVexNotAffectedVulnAssessmentRelationship
        | SecurityVexUnderInvestigationVulnAssessmentRelationship
        | SecurityVulnerability
        | SimplelicensingLicenseExpression
        | SimplelicensingSimpleLicensingText
        | SoftwareFile
        | SoftwarePackage
        | SoftwareSbom
        | SoftwareSnippet
        | Literal["NoAssertionElement"]
        | Literal["NoneElement"]
        | Literal["SpdxOrganization"]
        | Literal["expandedlicensing_NoAssertionLicense"]
        | Literal["expandedlicensing_NoneLicense"]
        | str
    ]
):
    model_config = ConfigDict(
        regex_engine="python-re",
    )
    root: (
        AiAIPackage
        | BuildBuild
        | Agent
        | Annotation
        | Bom
        | Bundle
        | IndividualElement
        | LifecycleScopedRelationship
        | Organization
        | Person
        | Relationship
        | SoftwareAgent
        | SpdxDocument
        | Tool
        | DatasetDatasetPackage
        | ExpandedlicensingConjunctiveLicenseSet
        | ExpandedlicensingCustomLicense
        | ExpandedlicensingCustomLicenseAddition
        | ExpandedlicensingDisjunctiveLicenseSet
        | ExpandedlicensingIndividualLicensingInfo
        | ExpandedlicensingListedLicense
        | ExpandedlicensingListedLicenseException
        | ExpandedlicensingOrLaterOperator
        | ExpandedlicensingWithAdditionOperator
        | SecurityCvssV2VulnAssessmentRelationship
        | SecurityCvssV3VulnAssessmentRelationship
        | SecurityCvssV4VulnAssessmentRelationship
        | SecurityEpssVulnAssessmentRelationship
        | SecurityExploitCatalogVulnAssessmentRelationship
        | SecuritySsvcVulnAssessmentRelationship
        | SecurityVexAffectedVulnAssessmentRelationship
        | SecurityVexFixedVulnAssessmentRelationship
        | SecurityVexNotAffectedVulnAssessmentRelationship
        | SecurityVexUnderInvestigationVulnAssessmentRelationship
        | SecurityVulnerability
        | SimplelicensingLicenseExpression
        | SimplelicensingSimpleLicensingText
        | SoftwareFile
        | SoftwarePackage
        | SoftwareSbom
        | SoftwareSnippet
        | Literal["NoAssertionElement"]
        | Literal["NoneElement"]
        | Literal["SpdxOrganization"]
        | Literal["expandedlicensing_NoAssertionLicense"]
        | Literal["expandedlicensing_NoneLicense"]
        | constr(pattern=r"^(?!_:).+:.+")
        | constr(pattern=r"^_:.+")
    )


class PropRelationshipFrom(
    RootModel[
        AiAIPackage
        | BuildBuild
        | Agent
        | Annotation
        | Bom
        | Bundle
        | IndividualElement
        | LifecycleScopedRelationship
        | Organization
        | Person
        | Relationship
        | SoftwareAgent
        | SpdxDocument
        | Tool
        | DatasetDatasetPackage
        | ExpandedlicensingConjunctiveLicenseSet
        | ExpandedlicensingCustomLicense
        | ExpandedlicensingCustomLicenseAddition
        | ExpandedlicensingDisjunctiveLicenseSet
        | ExpandedlicensingIndividualLicensingInfo
        | ExpandedlicensingListedLicense
        | ExpandedlicensingListedLicenseException
        | ExpandedlicensingOrLaterOperator
        | ExpandedlicensingWithAdditionOperator
        | SecurityCvssV2VulnAssessmentRelationship
        | SecurityCvssV3VulnAssessmentRelationship
        | SecurityCvssV4VulnAssessmentRelationship
        | SecurityEpssVulnAssessmentRelationship
        | SecurityExploitCatalogVulnAssessmentRelationship
        | SecuritySsvcVulnAssessmentRelationship
        | SecurityVexAffectedVulnAssessmentRelationship
        | SecurityVexFixedVulnAssessmentRelationship
        | SecurityVexNotAffectedVulnAssessmentRelationship
        | SecurityVexUnderInvestigationVulnAssessmentRelationship
        | SecurityVulnerability
        | SimplelicensingLicenseExpression
        | SimplelicensingSimpleLicensingText
        | SoftwareFile
        | SoftwarePackage
        | SoftwareSbom
        | SoftwareSnippet
        | Literal["NoAssertionElement"]
        | Literal["NoneElement"]
        | Literal["SpdxOrganization"]
        | Literal["expandedlicensing_NoAssertionLicense"]
        | Literal["expandedlicensing_NoneLicense"]
        | str
    ]
):
    model_config = ConfigDict(
        regex_engine="python-re",
    )
    root: (
        AiAIPackage
        | BuildBuild
        | Agent
        | Annotation
        | Bom
        | Bundle
        | IndividualElement
        | LifecycleScopedRelationship
        | Organization
        | Person
        | Relationship
        | SoftwareAgent
        | SpdxDocument
        | Tool
        | DatasetDatasetPackage
        | ExpandedlicensingConjunctiveLicenseSet
        | ExpandedlicensingCustomLicense
        | ExpandedlicensingCustomLicenseAddition
        | ExpandedlicensingDisjunctiveLicenseSet
        | ExpandedlicensingIndividualLicensingInfo
        | ExpandedlicensingListedLicense
        | ExpandedlicensingListedLicenseException
        | ExpandedlicensingOrLaterOperator
        | ExpandedlicensingWithAdditionOperator
        | SecurityCvssV2VulnAssessmentRelationship
        | SecurityCvssV3VulnAssessmentRelationship
        | SecurityCvssV4VulnAssessmentRelationship
        | SecurityEpssVulnAssessmentRelationship
        | SecurityExploitCatalogVulnAssessmentRelationship
        | SecuritySsvcVulnAssessmentRelationship
        | SecurityVexAffectedVulnAssessmentRelationship
        | SecurityVexFixedVulnAssessmentRelationship
        | SecurityVexNotAffectedVulnAssessmentRelationship
        | SecurityVexUnderInvestigationVulnAssessmentRelationship
        | SecurityVulnerability
        | SimplelicensingLicenseExpression
        | SimplelicensingSimpleLicensingText
        | SoftwareFile
        | SoftwarePackage
        | SoftwareSbom
        | SoftwareSnippet
        | Literal["NoAssertionElement"]
        | Literal["NoneElement"]
        | Literal["SpdxOrganization"]
        | Literal["expandedlicensing_NoAssertionLicense"]
        | Literal["expandedlicensing_NoneLicense"]
        | constr(pattern=r"^(?!_:).+:.+")
        | constr(pattern=r"^_:.+")
    )


class PropRelationshipTo(
    RootModel[
        AiAIPackage
        | BuildBuild
        | Agent
        | Annotation
        | Bom
        | Bundle
        | IndividualElement
        | LifecycleScopedRelationship
        | Organization
        | Person
        | Relationship
        | SoftwareAgent
        | SpdxDocument
        | Tool
        | DatasetDatasetPackage
        | ExpandedlicensingConjunctiveLicenseSet
        | ExpandedlicensingCustomLicense
        | ExpandedlicensingCustomLicenseAddition
        | ExpandedlicensingDisjunctiveLicenseSet
        | ExpandedlicensingIndividualLicensingInfo
        | ExpandedlicensingListedLicense
        | ExpandedlicensingListedLicenseException
        | ExpandedlicensingOrLaterOperator
        | ExpandedlicensingWithAdditionOperator
        | SecurityCvssV2VulnAssessmentRelationship
        | SecurityCvssV3VulnAssessmentRelationship
        | SecurityCvssV4VulnAssessmentRelationship
        | SecurityEpssVulnAssessmentRelationship
        | SecurityExploitCatalogVulnAssessmentRelationship
        | SecuritySsvcVulnAssessmentRelationship
        | SecurityVexAffectedVulnAssessmentRelationship
        | SecurityVexFixedVulnAssessmentRelationship
        | SecurityVexNotAffectedVulnAssessmentRelationship
        | SecurityVexUnderInvestigationVulnAssessmentRelationship
        | SecurityVulnerability
        | SimplelicensingLicenseExpression
        | SimplelicensingSimpleLicensingText
        | SoftwareFile
        | SoftwarePackage
        | SoftwareSbom
        | SoftwareSnippet
        | Literal["NoAssertionElement"]
        | Literal["NoneElement"]
        | Literal["SpdxOrganization"]
        | Literal["expandedlicensing_NoAssertionLicense"]
        | Literal["expandedlicensing_NoneLicense"]
        | str
    ]
):
    model_config = ConfigDict(
        regex_engine="python-re",
    )
    root: (
        AiAIPackage
        | BuildBuild
        | Agent
        | Annotation
        | Bom
        | Bundle
        | IndividualElement
        | LifecycleScopedRelationship
        | Organization
        | Person
        | Relationship
        | SoftwareAgent
        | SpdxDocument
        | Tool
        | DatasetDatasetPackage
        | ExpandedlicensingConjunctiveLicenseSet
        | ExpandedlicensingCustomLicense
        | ExpandedlicensingCustomLicenseAddition
        | ExpandedlicensingDisjunctiveLicenseSet
        | ExpandedlicensingIndividualLicensingInfo
        | ExpandedlicensingListedLicense
        | ExpandedlicensingListedLicenseException
        | ExpandedlicensingOrLaterOperator
        | ExpandedlicensingWithAdditionOperator
        | SecurityCvssV2VulnAssessmentRelationship
        | SecurityCvssV3VulnAssessmentRelationship
        | SecurityCvssV4VulnAssessmentRelationship
        | SecurityEpssVulnAssessmentRelationship
        | SecurityExploitCatalogVulnAssessmentRelationship
        | SecuritySsvcVulnAssessmentRelationship
        | SecurityVexAffectedVulnAssessmentRelationship
        | SecurityVexFixedVulnAssessmentRelationship
        | SecurityVexNotAffectedVulnAssessmentRelationship
        | SecurityVexUnderInvestigationVulnAssessmentRelationship
        | SecurityVulnerability
        | SimplelicensingLicenseExpression
        | SimplelicensingSimpleLicensingText
        | SoftwareFile
        | SoftwarePackage
        | SoftwareSbom
        | SoftwareSnippet
        | Literal["NoAssertionElement"]
        | Literal["NoneElement"]
        | Literal["SpdxOrganization"]
        | Literal["expandedlicensing_NoAssertionLicense"]
        | Literal["expandedlicensing_NoneLicense"]
        | constr(pattern=r"^(?!_:).+:.+")
        | constr(pattern=r"^_:.+")
    )


class PropAnnotationSubject(
    RootModel[
        AiAIPackage
        | BuildBuild
        | Agent
        | Annotation
        | Bom
        | Bundle
        | IndividualElement
        | LifecycleScopedRelationship
        | Organization
        | Person
        | Relationship
        | SoftwareAgent
        | SpdxDocument
        | Tool
        | DatasetDatasetPackage
        | ExpandedlicensingConjunctiveLicenseSet
        | ExpandedlicensingCustomLicense
        | ExpandedlicensingCustomLicenseAddition
        | ExpandedlicensingDisjunctiveLicenseSet
        | ExpandedlicensingIndividualLicensingInfo
        | ExpandedlicensingListedLicense
        | ExpandedlicensingListedLicenseException
        | ExpandedlicensingOrLaterOperator
        | ExpandedlicensingWithAdditionOperator
        | SecurityCvssV2VulnAssessmentRelationship
        | SecurityCvssV3VulnAssessmentRelationship
        | SecurityCvssV4VulnAssessmentRelationship
        | SecurityEpssVulnAssessmentRelationship
        | SecurityExploitCatalogVulnAssessmentRelationship
        | SecuritySsvcVulnAssessmentRelationship
        | SecurityVexAffectedVulnAssessmentRelationship
        | SecurityVexFixedVulnAssessmentRelationship
        | SecurityVexNotAffectedVulnAssessmentRelationship
        | SecurityVexUnderInvestigationVulnAssessmentRelationship
        | SecurityVulnerability
        | SimplelicensingLicenseExpression
        | SimplelicensingSimpleLicensingText
        | SoftwareFile
        | SoftwarePackage
        | SoftwareSbom
        | SoftwareSnippet
        | Literal["NoAssertionElement"]
        | Literal["NoneElement"]
        | Literal["SpdxOrganization"]
        | Literal["expandedlicensing_NoAssertionLicense"]
        | Literal["expandedlicensing_NoneLicense"]
        | str
    ]
):
    model_config = ConfigDict(
        regex_engine="python-re",
    )
    root: (
        AiAIPackage
        | BuildBuild
        | Agent
        | Annotation
        | Bom
        | Bundle
        | IndividualElement
        | LifecycleScopedRelationship
        | Organization
        | Person
        | Relationship
        | SoftwareAgent
        | SpdxDocument
        | Tool
        | DatasetDatasetPackage
        | ExpandedlicensingConjunctiveLicenseSet
        | ExpandedlicensingCustomLicense
        | ExpandedlicensingCustomLicenseAddition
        | ExpandedlicensingDisjunctiveLicenseSet
        | ExpandedlicensingIndividualLicensingInfo
        | ExpandedlicensingListedLicense
        | ExpandedlicensingListedLicenseException
        | ExpandedlicensingOrLaterOperator
        | ExpandedlicensingWithAdditionOperator
        | SecurityCvssV2VulnAssessmentRelationship
        | SecurityCvssV3VulnAssessmentRelationship
        | SecurityCvssV4VulnAssessmentRelationship
        | SecurityEpssVulnAssessmentRelationship
        | SecurityExploitCatalogVulnAssessmentRelationship
        | SecuritySsvcVulnAssessmentRelationship
        | SecurityVexAffectedVulnAssessmentRelationship
        | SecurityVexFixedVulnAssessmentRelationship
        | SecurityVexNotAffectedVulnAssessmentRelationship
        | SecurityVexUnderInvestigationVulnAssessmentRelationship
        | SecurityVulnerability
        | SimplelicensingLicenseExpression
        | SimplelicensingSimpleLicensingText
        | SoftwareFile
        | SoftwarePackage
        | SoftwareSbom
        | SoftwareSnippet
        | Literal["NoAssertionElement"]
        | Literal["NoneElement"]
        | Literal["SpdxOrganization"]
        | Literal["expandedlicensing_NoAssertionLicense"]
        | Literal["expandedlicensing_NoneLicense"]
        | constr(pattern=r"^(?!_:).+:.+")
        | constr(pattern=r"^_:.+")
    )


class PropExternalMapDefiningArtifact(
    RootModel[
        AiAIPackage
        | DatasetDatasetPackage
        | SecurityVulnerability
        | SoftwareFile
        | SoftwarePackage
        | SoftwareSnippet
        | str
    ]
):
    model_config = ConfigDict(
        regex_engine="python-re",
    )
    root: (
        AiAIPackage
        | DatasetDatasetPackage
        | SecurityVulnerability
        | SoftwareFile
        | SoftwarePackage
        | SoftwareSnippet
        | constr(pattern=r"^(?!_:).+:.+")
        | constr(pattern=r"^_:.+")
    )


class PropSecurityVulnAssessmentRelationshipSecurityAssessedElement(
    RootModel[
        AiAIPackage | DatasetDatasetPackage | SoftwareFile | SoftwarePackage | SoftwareSnippet | str
    ]
):
    model_config = ConfigDict(
        regex_engine="python-re",
    )
    root: (
        AiAIPackage
        | DatasetDatasetPackage
        | SoftwareFile
        | SoftwarePackage
        | SoftwareSnippet
        | constr(pattern=r"^(?!_:).+:.+")
        | constr(pattern=r"^_:.+")
    )


class Document2(BaseModel):
    model_config = ConfigDict(
        extra="forbid",
    )
    field_context: Literal["https://spdx.org/rdf/3.0.1/spdx-context.jsonld"] = Field(
        ..., alias="@context"
    )


class Document(RootModel[Document1 | Document2]):
    root: Document1 | Document2


Document1.model_rebuild()
CreationInfoProps.model_rebuild()
ElementProps.model_rebuild()
ExternalMapProps.model_rebuild()
CreationInfo.model_rebuild()
ElementCollectionProps.model_rebuild()
IndividualElementProps.model_rebuild()
RelationshipProps.model_rebuild()
ToolProps.model_rebuild()
ExpandedlicensingLicenseAdditionProps.model_rebuild()
SimplelicensingAnyLicenseInfoProps.model_rebuild()
SimplelicensingSimpleLicensingTextProps.model_rebuild()
BuildBuildProps.model_rebuild()
AgentProps.model_rebuild()
AnnotationProps.model_rebuild()
ArtifactProps.model_rebuild()
ExternalMap.model_rebuild()
SpdxDocumentProps.model_rebuild()
BundleProps.model_rebuild()
IndividualElement.model_rebuild()
Relationship.model_rebuild()
SecurityVulnAssessmentRelationshipProps.model_rebuild()
LifecycleScopedRelationshipProps.model_rebuild()
Tool.model_rebuild()
ExpandedlicensingListedLicenseExceptionProps.model_rebuild()
ExpandedlicensingCustomLicenseAdditionProps.model_rebuild()
SimplelicensingLicenseExpressionProps.model_rebuild()
ExpandedlicensingConjunctiveLicenseSetProps.model_rebuild()
ExpandedlicensingDisjunctiveLicenseSetProps.model_rebuild()
ExpandedlicensingExtendableLicenseProps.model_rebuild()
ExpandedlicensingIndividualLicensingInfoProps.model_rebuild()
ExpandedlicensingWithAdditionOperatorProps.model_rebuild()
SimplelicensingSimpleLicensingText.model_rebuild()
BuildBuild.model_rebuild()
Agent.model_rebuild()
OrganizationProps.model_rebuild()
PersonProps.model_rebuild()
SoftwareAgentProps.model_rebuild()
Annotation.model_rebuild()
SecurityVulnerabilityProps.model_rebuild()
SoftwareSoftwareArtifactProps.model_rebuild()
PropElementCreationInfo.model_rebuild()
SpdxDocument.model_rebuild()
Bundle.model_rebuild()
BomProps.model_rebuild()
IndividualElementDerived.model_rebuild()
SecurityCvssV2VulnAssessmentRelationshipProps.model_rebuild()
SecurityCvssV3VulnAssessmentRelationshipProps.model_rebuild()
SecurityCvssV4VulnAssessmentRelationshipProps.model_rebuild()
SecurityEpssVulnAssessmentRelationshipProps.model_rebuild()
SecurityExploitCatalogVulnAssessmentRelationshipProps.model_rebuild()
SecuritySsvcVulnAssessmentRelationshipProps.model_rebuild()
SecurityVexVulnAssessmentRelationshipProps.model_rebuild()
LifecycleScopedRelationship.model_rebuild()
ExpandedlicensingListedLicenseException.model_rebuild()
ExpandedlicensingCustomLicenseAddition.model_rebuild()
SimplelicensingLicenseExpression.model_rebuild()
ExpandedlicensingConjunctiveLicenseSet.model_rebuild()
ExpandedlicensingDisjunctiveLicenseSet.model_rebuild()
ExpandedlicensingLicenseProps.model_rebuild()
ExpandedlicensingOrLaterOperatorProps.model_rebuild()
ExpandedlicensingIndividualLicensingInfo.model_rebuild()
ExpandedlicensingWithAdditionOperator.model_rebuild()
SimplelicensingSimpleLicensingTextDerived.model_rebuild()
BuildBuildDerived.model_rebuild()
Organization.model_rebuild()
Person.model_rebuild()
SoftwareAgent.model_rebuild()
AnnotationDerived.model_rebuild()
SecurityVulnerability.model_rebuild()
SoftwareFileProps.model_rebuild()
SoftwarePackageProps.model_rebuild()
SoftwareSnippetProps.model_rebuild()
PropSpdxDocumentImport.model_rebuild()
SpdxDocumentDerived.model_rebuild()
Bom.model_rebuild()
SoftwareSbomProps.model_rebuild()
SecurityCvssV2VulnAssessmentRelationship.model_rebuild()
SecurityCvssV3VulnAssessmentRelationship.model_rebuild()
SecurityCvssV4VulnAssessmentRelationship.model_rebuild()
SecurityEpssVulnAssessmentRelationship.model_rebuild()
SecurityExploitCatalogVulnAssessmentRelationship.model_rebuild()
SecuritySsvcVulnAssessmentRelationship.model_rebuild()
SecurityVexAffectedVulnAssessmentRelationshipProps.model_rebuild()
SecurityVexFixedVulnAssessmentRelationshipProps.model_rebuild()
SecurityVexNotAffectedVulnAssessmentRelationshipProps.model_rebuild()
SecurityVexUnderInvestigationVulnAssessmentRelationshipProps.model_rebuild()
LifecycleScopedRelationshipDerived.model_rebuild()
PropCreationInfoCreatedUsing.model_rebuild()
ExpandedlicensingListedLicenseExceptionDerived.model_rebuild()
ExpandedlicensingCustomLicenseAdditionDerived.model_rebuild()
SimplelicensingLicenseExpressionDerived.model_rebuild()
ExpandedlicensingConjunctiveLicenseSetDerived.model_rebuild()
ExpandedlicensingDisjunctiveLicenseSetDerived.model_rebuild()
ExpandedlicensingListedLicenseProps.model_rebuild()
ExpandedlicensingCustomLicenseProps.model_rebuild()
ExpandedlicensingOrLaterOperator.model_rebuild()
ExpandedlicensingIndividualLicensingInfoDerived.model_rebuild()
ExpandedlicensingWithAdditionOperatorDerived.model_rebuild()
OrganizationDerived.model_rebuild()
PersonDerived.model_rebuild()
SoftwareAgentDerived.model_rebuild()
SecurityVulnerabilityDerived.model_rebuild()
SoftwareFile.model_rebuild()
SoftwarePackage.model_rebuild()
AiAIPackageProps.model_rebuild()
DatasetDatasetPackageProps.model_rebuild()
SoftwareSnippet.model_rebuild()
SoftwareSbom.model_rebuild()
SecurityCvssV2VulnAssessmentRelationshipDerived.model_rebuild()
SecurityCvssV3VulnAssessmentRelationshipDerived.model_rebuild()
SecurityCvssV4VulnAssessmentRelationshipDerived.model_rebuild()
SecurityEpssVulnAssessmentRelationshipDerived.model_rebuild()
SecurityExploitCatalogVulnAssessmentRelationshipDerived.model_rebuild()
SecuritySsvcVulnAssessmentRelationshipDerived.model_rebuild()
SecurityVexAffectedVulnAssessmentRelationship.model_rebuild()
SecurityVexFixedVulnAssessmentRelationship.model_rebuild()
SecurityVexNotAffectedVulnAssessmentRelationship.model_rebuild()
SecurityVexUnderInvestigationVulnAssessmentRelationship.model_rebuild()
PropExpandedlicensingWithAdditionOperatorExpandedlicensingSubjectAddition.model_rebuild()
ExpandedlicensingListedLicense.model_rebuild()
ExpandedlicensingCustomLicense.model_rebuild()
ExpandedlicensingOrLaterOperatorDerived.model_rebuild()
AiAIPackage.model_rebuild()
DatasetDatasetPackage.model_rebuild()
SoftwareSnippetDerived.model_rebuild()
ElementCollectionDerived.model_rebuild()
BundleDerived.model_rebuild()
BomDerived.model_rebuild()
SoftwareSbomDerived.model_rebuild()
SecurityVexAffectedVulnAssessmentRelationshipDerived.model_rebuild()
SecurityVexFixedVulnAssessmentRelationshipDerived.model_rebuild()
SecurityVexNotAffectedVulnAssessmentRelationshipDerived.model_rebuild()
RelationshipDerived.model_rebuild()
SecurityVulnAssessmentRelationshipDerived.model_rebuild()
SecurityVexVulnAssessmentRelationshipDerived.model_rebuild()
SecurityVexUnderInvestigationVulnAssessmentRelationshipDerived.model_rebuild()
AnyClass.model_rebuild()
PropSpdxDocumentDataLicense.model_rebuild()
PropExpandedlicensingConjunctiveLicenseSetExpandedlicensingMember.model_rebuild()
PropExpandedlicensingDisjunctiveLicenseSetExpandedlicensingMember.model_rebuild()
PropExpandedlicensingWithAdditionOperatorExpandedlicensingSubjectExtendableLicense.model_rebuild()
PropElementCollectionElement.model_rebuild()
PropElementCollectionRootElement.model_rebuild()
PropRelationshipFrom.model_rebuild()
PropRelationshipTo.model_rebuild()
PropAnnotationSubject.model_rebuild()
